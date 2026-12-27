# tuneforge/qwen2.5-coder-0.5b-typescript-sdk

## Resumen

`tuneforge/qwen2.5-coder-0.5b-typescript-sdk` es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen2.5-Coder-0.5B, especializado en autocompletado de codigo TypeScript para el SDK oficial de Model Context Protocol (`modelcontextprotocol/typescript-sdk`). Lo publica el usuario tuneforge y esta pensado para integrarse en editores (llama.vscode, llama.vim) mediante un servidor local llama.cpp.

El modelo resuelve un problema muy acotado: completar huecos de codigo (fill-in-the-middle) dentro de un repositorio TypeScript concreto, con un modelo de 0,5B de parametros que puede ejecutarse en CPU de un portatil. No es un modelo conversacional: la model card lo describe explicitamente como "no chatea", sino que completa codigo en el editor.

Es relevante por su enfoque de evaluacion honesto y reproducible: el autor publica una medicion token a token sobre 22 archivos reservados (96 fragmentos, 3.429 tokens) donde el adaptador acierta el 71,3% frente al 69,7% del base, es decir, un 5% menos de errores. Ademas demuestra un flujo completo de fine-tuning LoRA en CPU (rank 16, 225 pasos, precision media) y distribucion via GGUF para llama.cpp, lo que lo convierte en un ejemplo practico de especializacion de un modelo pequeno en un dominio de codigo especifico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen2.5-Coder-0.5B |
| Parametros totales | Modelo base de 0,5B; parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el entrenamiento uso ejemplos de hasta 768 tokens) |
| Tipos de cuantizacion | GGUF (ejemplo oficial con Q8_0 del base); otros no disponibles |
| Idiomas soportados | No disponible en metadatos; el entrenamiento es solo codigo TypeScript |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT), GGUF (adapter.gguf para llama.cpp) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-Coder-0.5B, un transformer decoder-only de la familia Qwen2.5 orientado a codigo. El fine-tuning es un LoRA de rango 16 aplicado a todas las capas lineales, con tasa de aprendizaje 0,0002, una sola pasada y 225 pasos de hasta 8 ejemplos, cada uno de como maximo 768 tokens. El entrenamiento se ejecuto en CPU en precision media.

El conjunto de datos son 1.799 ejemplos extraidos del repositorio `modelcontextprotocol/typescript-sdk` en el commit `09a097deb9`, provenientes de hasta 300 archivos. Los ejemplos combinan huecos a rellenar (fill-in-the-middle, con las etiquetas especiales fim) y cuerpos de funciones documentadas. Para la evaluacion se reservaron archivos no usados en entrenamiento, excluyendo copias de codigo de entrenamiento, y se forzo el primer token de cada respuesta. El test consta de 96 fragmentos de 22 archivos, con 3.429 tokens totales, y compara aciertos exactos token a token (no ejecucion de codigo).

## Capacidades

- Autocompletado de codigo TypeScript en modo fill-in-the-middle (uso de las etiquetas fim del tokenizer Qwen2.5-Coder).
- Generacion de cuerpos de funciones documentadas coherentes con el estilo del SDK de Model Context Protocol.
- Prediccion de esquemas Zod (`z.object({...})`), importaciones y llamadas al API del SDK dentro del repositorio de entrenamiento.
- Inferencia local de baja latencia via llama.cpp y distribucion en GGUF.
- Integracion directa con plugins de editor (llama.vscode, llama.vim) que descubren el servidor en el puerto 8012.
- No soporta chat conversacional, ni tool calling, ni razonamiento multi-paso, ni vision o audio.

## Casos de uso

- Autocompletado en editor sobre codigo basado en `modelcontextprotocol/typescript-sdk`: el plugin de editor envia el contexto con las etiquetas fim y el modelo predice el hueco; con 0,5B corre en portatil sin GPU y sin salir de la maquina.
- Soporte a desarrolladores que escriben servidores MCP en TypeScript: sugiere registros `server.registerTool(...)` con su `inputSchema` Zod, que es exactamente el patron presente en el dataset.
- Completado de bloques de codigo de ejemplo y documentacion: genera cuerpos de funciones documentadas, util para prototipos y demos internas.
- Entorno de pruebas para investigacion en fine-tuning de codigo: el flujo (LoRA rank 16, 1.799 ejemplos, entrenamiento en CPU) es reproducible por partes interesadas en comparar adaptadores en dominios estrechos.
- Despliegue en entornos con restricciones de recursos o de red: llama-server con GGUF en Q8_0 permite servir a un editor local sin GPU dedicada.
- Comparativa metodologica de modelos de codigo pequenos: su evaluacion token a token sobre archivos reservados y el archivo `score.json` por archivo sirven de plantilla para medir ganancias de adaptadores LoRA.
- Autocompletado en CI para revisores estaticos: no es ejecutable de forma fiable, pero puede usarse como generador de sugerencias que despues se valida con el compilador y el linter.

## Benchmarks y rendimiento

Evaluacion del autor (aciertos exactos token a token sobre 96 fragmentos, 22 archivos reservados, 3.429 tokens):

| Modelo | Tokens correctos | Error relativo frente al base |
|---|---|---|
| Qwen2.5-Coder-0.5B (base) | 69,7% | referencia |
| tuneforge/qwen2.5-coder-0.5b-typescript-sdk | 71,3% | 5% menos de errores |

En el ejemplo cualitativo de la model card, el adaptador completa el hueco con `inputSchema: z.object({ city: z.string() })`, mientras el base genera `name: 'get-weather', description: ..., parameters: z.object({...})`. El autor advierte que un ejemplo no prueba nada y que la tabla es el test real. No hay resultados de MMLU, HumanEval, GSM8K ni de benchmarks de ejecucion.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. Con un base de 0,5B, la inferencia en GGUF Q8_0 ocupa del orden de unos cientos de MB, pero el dato no esta publicado; el autor indica que corre en un portatil y que el entrenamiento completo se hizo en CPU en precision media.
- GPU recomendadas: no disponibles. La model card no cita GPUs; el uso previsto es CPU con llama.cpp.
- Compatibilidad con GPU de consumo: el modelo de 0,5B entra en cualquier GPU de consumo, pero la model card solo documenta la via llama.cpp y el entrenamiento en CPU.
- Opciones de despliegue: llama.cpp con `llama-server -hf ggml-org/Qwen2.5-Coder-0.5B-Q8_0-GGUF --lora adapter.gguf --port 8012`; plugins llama.vscode y llama.vim; stack Python con `peft`, `transformers` y `torch` cargando el adaptador sobre el base. vLLM, Ollama o TGI no estan documentados en la informacion disponible.
- Latencia y throughput: no disponibles. La model card no publica mediciones; el ejemplo Python usa `do_sample=False` y `max_new_tokens=64`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la prueba del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tuneforge/qwen2.5-coder-0.5b-typescript-sdk | base 0,5B + LoRA | no disponible | 71,3% tokens correctos | Apache 2.0 | HF (adaptador PEFT y GGUF) |
| Qwen2.5-Coder-0.5B (base) | 0,5B | no disponible | 69,7% tokens correctos | Apache 2.0 | HF, GGUF oficiales |
| Qwen2.5-Coder de mayor tamano (1.5B, 7B, etc.) | 1,5B en adelante | no disponible en esta ficha | el autor afirma que un modelo mayor escribe mejor codigo, sin datos | Apache 2.0 en el repo oficial | HF, GGUF oficiales |
| Otros adaptadores LoRA sobre Qwen2.5-Coder-0.5B | base 0,5B + LoRA | no disponible | no disponible | habitual Apache 2.0 | HF |

No se han publicado resultados de benchmarks de MMLU, HumanEval o GSM8K en la informacion disponible; la unica comparativa cuantitativa es la del autor contra el base.

## Limitaciones y advertencias

- Conocimiento del repositorio congelado al commit `09a097deb9` y solo parcial: los ejemplos provienen de como maximo 300 archivos.
- Ganancia pequena: 5% menos de errores en la prueba del autor; los cambios frente al base son incrementales y dependen del estilo del SDK de entrenamiento.
- La evaluacion mide tokens correctos, no ejecucion: no hay pruebas de compilacion ni de correccion funcional del codigo generado.
- Modelo de 0,5B: el propio autor recomienda revisar las sugerencias antes de aceptarlas.
- No es un modelo conversacional ni soporta tool calling, agentes o instrucciones en lenguaje natural.
- Metadatos de idiomas no disponibles; el entrenamiento es exclusivamente en codigo TypeScript.
- Licencias del codigo fuente: Apache 2.0 y, en contribuciones antiguas, MIT, Copyright (c) 2024-2025 Model Context Protocol a Series of LF Projects, LLC; el autor incluye `SOURCE_LICENSE`. El proyecto Model Context Protocol no avala ni ha elaborado este modelo.
- El base GGUF recomendado es una copia Q8_0, por lo que la salida puede diferir ligeramente de la version en Python.
- Sesgos y riesgo de alucinacion de las dependencias (por ejemplo, nombres de API o esquemas Zod inventados): no hay estudio publicado; dado el tamano y el dataset estrecho, conviene validar con el compilador y el linter.
- Alcance del recuento de parametros sin verificar segun la ficha de HF; no se deben inferir tamanos de peso ni VRAM a partir de el.

## Enlaces

- Pagina del modelo en Hugging Face: https://huggingface.co/tuneforge/qwen2.5-coder-0.5b-typescript-sdk
- Archivo GGUF del adaptador: https://huggingface.co/tuneforge/qwen2.5-coder-0.5b-typescript-sdk/resolve/main/adapter.gguf
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B
- GGUF Q8_0 del base: https://huggingface.co/ggml-org/Qwen2.5-Coder-0.5B-Q8_0-GGUF
- Repositorio TypeScript SDK: https://github.com/modelcontextprotocol/typescript-sdk
- Commit usado en el entrenamiento: https://github.com/modelcontextprotocol/typescript-sdk/tree/09a097deb995baa66467bf044d21b62c1f9a0eef
- Plataforma de fine-tuning: https://tuneforge.me
