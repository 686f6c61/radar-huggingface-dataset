# OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-BF16

## Resumen

OpenInline Go FIM 1.5B es un ajuste fino del modelo Qwen2.5-Coder-1.5B de Alibaba, especializado en autocompletado de codigo Go mediante la tecnica fill-in-the-middle (FIM). Lo desarrolla OpenInline, un proyecto experimental que publica la version 0.1.0 de este checkpoint. El modelo resuelve un problema concreto: dada una porcion de codigo Go con un hueco, rellenar ese hueco de forma coherente con el contexto anterior y posterior, algo que los modelos generalistas no hacen de forma nativa con la precision requerida en un editor.

El ajuste se realizo con LoRA sobre las proyecciones de atencion (Q, K, V y salida) de las capas 16 a 27 del modelo base, congelado en BF16, y posteriormente se fusiono en un checkpoint unico en BF16. El resultado es un modelo de 1.543.714.304 parametros (1,5B) que mantiene la arquitectura transformer de Qwen2, con un contexto heredado del base y licencia Apache-2.0.

Su relevancia radica en que ofrece una alternativa ligera y ejecutable en hardware modesto (incluso CPU) para asistentes de codigo Go en editores, con metricas publicadas de recuperacion exacta y latencia en un Mac Studio. Ademas, el autor publica variantes cuantizadas (MLX 8-bit, MLX 4-bit, GGUF) y un adaptador LoRA separado, lo que facilita su integracion en distintos entornos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 (1,5B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen2.5-Coder-1.5B) |
| Tipos de cuantizacion | BF16 (checkpoint principal), MLX 8-bit, MLX 4-bit, GGUF Q8_0, GGUF Q4_K_M |
| Idiomas soportados | no disponible (especializado en codigo Go; el base soporta multiples lenguajes) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16); conversiones MLX y GGUF disponibles |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B Base, un transformer decoder-only de la familia Qwen2 congelado en BF16. Sobre el se entreno un adaptador LoRA en FP32 con rango 16 y alpha 32, aplicado a las proyecciones Q, K, V y de salida de las capas 16 a 27, en una sola pasada. El paso 320 fue seleccionado por menor perdida sobre 453 ejemplos de validacion. Posteriormente, el adaptador se fusiono en 48 matrices de atencion de `model.safetensors` usando aritmetica FP32 y redondeo unico a BF16; el resto de tensores, tokenizer y configuracion coinciden con el modelo base.

El conjunto de entrenamiento, G06, consta de 20.000 huecos (gaps) extraidos de 16.024 archivos de 1.213 proyectos del dataset Go Fix SFT. Se excluyeron 73 archivos marcados y sus grupos duplicados, se reemplazaron 100 ejemplos y se entreno desde el base original. Las licencias registradas de los repositorios eran Apache-2.0, MIT, ISC y BSD 2 y 3 clausulas. La innovacion principal es el uso de los tokens FIM de Qwen (etiquetas fim_prefix, fim_suffix y fim_middle) para tareas de completado en linea, con decodificacion greedy y sin plantilla de chat.

## Capacidades

- Completado de codigo Go mediante fill-in-the-middle: rellena huecos entre un prefijo y un sufijo dados.
- Generacion de texto y codigo en general, heredada del modelo base Qwen2.5-Coder-1.5B.
- Razonamiento sobre codigo y matematicas basicas, segun las capacidades del base.
- Soporte de tool calling / function calling: no disponible de forma especifica en esta ficha (el base Qwen2.5-Coder lo soporta, pero no se documenta en este ajuste).
- Soporte de agentes y razonamiento multi-paso: no documentado para este checkpoint.
- Capacidades multilingues: no documentadas especificamente; el ajuste esta orientado a Go.
- Capacidad especial: modo FIM nativo con tokens dedicados y decodificacion greedy recomendada.

## Casos de uso

- Autocompletado en editores de codigo Go: el modelo recibe el texto antes y despues del cursor con los tokens FIM y genera el fragmento intermedio. Su tamano de 1,5B permite ejecucion local en CPU o GPU modesta, con latencias medianas de 85-157 ms segun cuantizacion en las pruebas del autor.
- Relleno de expresiones y lineas incompletas: util para completar operandos, condiciones o llamadas a funciones en archivos Go existentes, preservando el espaciado y evitando duplicar caracteres del sufijo.
- Asistente de refactorizacion asistida: dado un bloque de codigo con una seccion marcada, el modelo propone el reemplazo coherente con el contexto circundante, integrable en extensiones de IDE.
- Generacion de tests unitarios en Go: a partir de una firma de funcion y su contexto, el modelo puede completar el cuerpo de pruebas siguiendo el estilo del proyecto.
- Correccion de errores sintacticos o logicos: el modo FIM permite insertar la correccion en el punto exacto del fallo, manteniendo la estructura del archivo.
- Pipeline de CI/CD para sugerencias de parches: el modelo puede integrarse en herramientas que propongan cambios sobre lineas marcadas, con validacion posterior mediante compilacion y tests.
- Educacion y formacion en Go: sirve como asistente que completa ejemplos y ejercicios, con la ventaja de ejecutarse localmente sin enviar codigo a servicios externos.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (replays seriales en un Mac Studio; las cinco primeras filas con una build local de oMLX, las de GGUF con llama.cpp v1.1.1):

| Modelo | Fresh exact /200 | Regression exact /582 | Behavioral passes /107 | Passes within 250 ms /107 | HumanEval-X Go /146 | Mediana / p95 ms |
|---|---:|---:|---:|---:|---:|---:|
| Base Q8 | 100 | 221 | 48 | 45 | 129 | 157 / 462 |
| Base Q8 + LoRA | 118 | 280 | 53 | 53 | 129 | 85 / 185 |
| Fused BF16 | 114 | 275 | 53 | 53 | 129 | 95 / 229 |
| MLX 8-bit | 117 | 279 | 54 | 54 | 130 | 83 / 180 |
| MLX 4-bit | 101 | 252 | 49 | 49 | 126 | 78 / 160 |
| GGUF Q8_0 | 116 | 294 | 54 | 54 | 129 | 126 / 237 |
| GGUF Q4_K_M | 113 | 289 | 50 | 50 | 131 | 114 / 227 |

El conjunto "fresh" usa dos huecos por proyecto de 100 repositorios Go adicionales sin solapamiento con el conjunto de entrenamiento. El conjunto de regresion fijo de 582 huecos abarca 184 proyectos y se uso repetidamente durante el desarrollo. La recuperacion exacta mide coincidencia con el texto original; otras completaciones correctas son posibles. HumanEval-X incluye 146 tareas Go elegibles. El autor advierte que no hay medicion de aceptacion por parte de desarrolladores en campo.

## Requisitos de hardware

- VRAM estimada: el checkpoint BF16 ocupa aproximadamente 3,1 GB en disco; en inferencia BF16 requiere en torno a 3-4 GB de memoria. Las variantes MLX 4-bit y GGUF Q4_K_M reducen el uso a aproximadamente 1-1,5 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para BF16 (RTX 3060, RTX 4060, etc.); A100 o H100 no son necesarias por el tamano del modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU (el ejemplo de la model card se ejecuta en CPU tras la primera descarga).
- Opciones de despliegue: Transformers (PyTorch), MLX-LM, llama.cpp (GGUF), y potencialmente vLLM o TGI por compatibilidad con Qwen2, aunque no se documentan explicitamente.
- Latencia y throughput: medianas de 78-157 ms y p95 de 160-462 ms sobre 512 casos de editor Go en un Mac Studio, segun la cuantizacion. El throughput no se publica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline Go FIM 1.5B | 1,5B | no disponible | FIM en Go | Apache-2.0 | Hugging Face (BF16, MLX, GGUF, LoRA) |
| Qwen2.5-Coder-1.5B (base) | 1,5B | no disponible | Codigo general | Apache-2.0 | Hugging Face |
| Qwen2.5-Coder-7B | 7B | no disponible | Codigo general | Apache-2.0 | Hugging Face |
| CodeLlama-1.3B / 7B | 1,3B / 7B | no disponible | Codigo general | Llama 2 custom | Hugging Face |

La comparativa se limita a modelos de la misma familia y tamano, ya que no se dispone de datos de benchmarks de otros modelos especializados en Go FIM en la informacion proporcionada. El autor solo compara su ajuste con el base Q8 y sus propias cuantizaciones.

## Limitaciones y advertencias

- Modelo experimental (v0.1.0): el autor lo etiqueta como experimental, por lo que su robustez en produccion no esta garantizada.
- Riesgo de alucinacion: como todo modelo generativo, puede producir completaciones sintacticamente validas pero semanticamente incorrectas; se recomienda validacion con compilacion y tests.
- Especializacion estrecha: orientado a Go y a tareas FIM; su rendimiento en otros lenguajes o en generacion libre no esta documentado.
- Duplicacion de sufijo: la model card advierte de comprobar caracteres duplicados del sufijo al insertar la respuesta y de preservar el espaciado.
- Sesgos: no se documentan sesgos especificos, pero el entrenamiento con repositorios publicos puede heredar sesgos de estilo y practicas de esos proyectos.
- Licencia: Apache-2.0 permite uso comercial, pero el dataset de entrenamiento incluye repositorios con licencias MIT, ISC, BSD y Apache-2.0; el autor advierte que el cribado automatizado puede pasar por alto terminos a nivel de archivo o de terceros.
- Incompatibilidad del LoRA: el adaptador LoRA solo debe usarse con el modelo base 1.5B sin adaptar; aplicarlo a un checkpoint fusionado duplicaria la especializacion, y los checkpoints Instruct y 7B son incompatibles.
- Contexto: no se especifica la longitud de contexto efectiva de este ajuste, lo que limita la planificacion de casos con archivos muy grandes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-BF16
- Repositorio OpenInline: https://github.com/OpenInline/OpenInline
- Adaptador LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-LoRA
- Variante MLX 8-bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-MLX-8bit
- Variante MLX 4-bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-MLX-4bit
- Variante GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B/tree/df3ce67c0e24480f20468b6ef2894622d69eb73b
- Dataset Go Fix SFT: https://huggingface.co/datasets/sumpterc/go-fix-sft/tree/2437eac046ed6318d9b42d332b54ca516bdb5959
- Licencias y avisos del dataset: https://huggingface.co/datasets/sumpterc/go-fix-sft/blob/2437eac046ed6318d9b42d332b54ca516bdb5959/third_
