# Xylolabs/Llama-3.2-3B-Instruct-Tenstorrent-Tensix-BFP4

## Resumen

Llama-3.2-3B-Instruct-Tenstorrent-Tensix-BFP4 es una versión cuantizada del modelo meta-llama/Llama-3.2-3B-Instruct, publicada por Xylolabs y orientada específicamente a la inferencia sobre aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). El repositorio agrupa dos variantes de cuantización en block floating point: BFP4 (atención y MLP en bfloat4_b) y BFP8 (atención y MLP en bfloat8_b), cada una en su propia carpeta junto con los pesos restantes en bf16.

El modelo base es un transformer denso de 3.212.749.824 parámetros desarrollado por Meta, con una ventana de contexto de 128.000 tokens y capacidad multilingüe (oficialmente inglés, alemán, francés, italiano, portugués, hindi, español y tailandés; la model card de esta versión declara en y ko). La contribución de Xylolabs no es un nuevo entrenamiento, sino un pipeline de cuantización (tensix-bfp-gptq v0.1.0) que adapta los pesos al formato nativo de los NPU Tensix, reduciendo el peso empaquetado a 2,374 GB en BFP4 y 3,783 GB en BFP8.

Su relevancia es práctica: permite ejecutar un modelo de 3B con pérdida de calidad medida (KL medio frente a BF16 de 0,0442 en BFP4 y 0,0008 en BFP8) sobre hardware Tenstorrent, una alternativa a GPU para despliegue en el borde y en clústeres de bajo consumo. El repositorio tiene 123 descargas y ningún "like" en el momento de la consulta, lo que indica una adopción todavía incipiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Llama 3.2), pesos cuantizados en block floating point para Tensix |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (heredada de Llama 3.2 3B Instruct; no se especifica en la model card de esta versión) |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atención y MLP, resto bf16) y BFP8 (bfloat8_b en atención y MLP, resto bf16) |
| Idiomas soportados | en, ko (según la model card de esta versión) |
| Licencia | Llama 3.2 Community License (con Acceptable Use Policy); herramientas pack_tensix.py y verify_grid.py bajo Apache 2.0 |
| Formato de pesos | safetensors (carpetas bfp4/ y bfp8/), más scripts de empaquetado para Tensix |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only denso de Meta con 3.212.749.824 parámetros, entrenado con el pipeline estándar de Llama 3.2 (preentrenamiento masivo, ajuste supervisado y optimización por preferencias). La model card de esta versión no aporta detalles sobre número de tokens de entrenamiento, composición del corpus ni etapas de RLHF/DPO, por lo que esos datos deben consultarse en la model card original de meta-llama/Llama-3.2-3B-Instruct.

La innovación técnica de esta publicación es la cuantización en block floating point (BFP) implementada en tensix-bfp-gptq v0.1.0. En BFP4, las capas de atención y MLP se almacenan en bfloat4_b (bloques con mantisa de 4 bits y exponente compartido), mientras que el resto de tensores permanece en bf16. En BFP8 se aplica el mismo esquema con mantisa de 8 bits. La calidad se mide con divergencia KL media frente a la referencia BF16: 0,0442 para BFP4 y 0,0008 para BFP8. El repositorio incluye pack_tensix.py y verify_grid.py para empaquetar los pesos y verificar el round-trip en el dispositivo Tensix.

## Capacidades

- Generación de texto conversacional con plantilla de chat (apply_chat_template) y modo instruct.
- Razonamiento y respuesta a preguntas de conocimiento general, con contexto largo de hasta 128.000 tokens en el modelo base.
- Generación de código y matemáticas a nivel de un modelo de 3B, adecuado para tareas acotadas.
- Capacidades multilingües limitadas en esta versión a inglés y coreano según la model card; el base soporta más idiomas oficialmente.
- No se documenta soporte de tool calling ni function calling en la model card de esta versión.
- No se documenta modo de razonamiento extendido (thinking) ni etiquetas think.
- No se documenta visión ni audio: es un modelo exclusivamente de texto.
- Inferencia sobre NPU Tenstorrent Tensix (Wormhole, Blackhole) mediante empaquetado con pack_tensix.py.

## Casos de uso

- Despliegue en borde con NPU Tenstorrent: usar la carpeta bfp4/ (2,374 GB) para ejecutar el modelo en dispositivos Wormhole o Blackhole con requisitos de memoria reducidos, empaquetando los pesos con pack_tensix.py y verificando con verify_grid.py.
- Asistentes conversacionales de bajo coste: el formato BFP8 (3,783 GB) mantiene una KL de 0,0008 frente a BF16, adecuado para chatbots multi-turno donde la fidelidad importa más que el ahorro de memoria.
- Generación de texto en pipelines de CI/CD: integración vía transformers con device_map="auto" y dtype="bfloat16" para tareas de resumen, clasificación o generación de descripciones en inglés y coreano.
- Prototipado de investigación en cuantización: comparar BFP4 frente a BFP8 con la métrica KL publicada para estudiar el impacto de la precisión en tareas downstream.
- Procesamiento de documentos largos en inglés: aprovechar la ventana de contexto del modelo base (128.000 tokens) para resumir o extraer información de textos extensos, siempre que la memoria del dispositivo lo permita.
- Evaluación de hardware alternativo a GPU: banco de pruebas para medir latencia y throughput de Llama 3.2 3B en Tensix frente a A100 o RTX 4090 en el mismo modelo base.
- Generación de código asistida en entornos con restricciones de memoria: usar BFP4 para autocompletado o explicación de fragmentos en inglés dentro de IDE o scripts.

## Benchmarks y rendimiento

La model card solo publica la divergencia KL media frente a BF16 para cada formato:

| Formato | Tamano empaquetado (GB) | KL media vs BF16 |
|---|---|---|
| Xylolabs BFP4 | 2,374 | 0,0442 |
| Xylolabs BFP8 | 3,783 | 0,0008 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card remite a BENCHMARKS.md del repositorio para la comparación completa, pero esos datos no se incluyen en el material proporcionado.

## Requisitos de hardware

- VRAM/RAM estimada: BFP4 requiere al menos 2,374 GB de pesos empaquetados; BFP8, 3,783 GB. A ello hay que sumar activaciones, caché KV y overhead del runtime, por lo que en la práctica se recomienda al menos 4-6 GB para BFP4 y 6-8 GB para BFP8 en contextos moderados.
- GPU recomendadas: el modelo está pensado para NPU Tenstorrent Tensix (Wormhole, Blackhole). Para ejecución en GPU convencional, una RTX 3060 de 12 GB o superior es suficiente para BFP4/BFP8; A100 o H100 no son necesarias por el tamaño del modelo.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más para BFP4 y 8 GB o más para BFP8, siempre que se use el runtime adecuado.
- Opciones de despliegue: transformers con device_map="auto" y dtype="bfloat16" (según la model card); para Tensix, pack_tensix.py y verify_grid.py del repositorio. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct-Tenstorrent-Tensix-BFP4 (este) | 3,21B | 128.000 (heredado) | Llama 3.2 Community | Hugging Face, safetensors BFP4/BFP8 | Cuantizado para NPU Tensix |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | 128.000 | Llama 3.2 Community | Hugging Face, safetensors BF16 | Modelo base sin cuantizar |
| Qwen2.5-3B-Instruct | 3,09B | 32.768 | Apache 2.0 | Hugging Face, safetensors/GGUF | Alternativa con licencia permisiva |
| Phi-3.5-mini-instruct | 3,82B | 128.000 | MIT | Hugging Face, safetensors/GGUF | Alternativa con licencia MIT |

No se dispone de datos de rendimiento comparativo (MMLU, HumanEval, GSM8K) en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una pérdida de calidad medible (KL media 0,0442 frente a BF16), superior a la de BFP8 (0,0008); evaluar el impacto en la tarea concreta antes de producción.
- El modelo base es de 3B parámetros: capacidad limitada de razonamiento complejo y mayor riesgo de alucinación que modelos de mayor tamaño.
- Idiomas declarados en esta versión: solo inglés y coreano; el rendimiento en otros idiomas no está garantizado.
- Licencia Llama 3.2 Community: restricciones de uso comercial y obligaciones de la Acceptable Use Policy; revisar los términos antes de desplegar.
- Dependencia del hardware Tensix para el empaquetado nativo; en GPU convencional se ejecuta vía transformers, pero sin las ventajas de rendimiento del NPU.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento extendido en esta versión.
- Adopción muy baja (123 descargas, 0 likes): menor validación comunitaria y soporte.
- El repositorio agrupa BFP4 y BFP8 desde el 27-11-2026; versiones anteriores estaban en repos separados, lo que puede afectar a enlaces y scripts antiguos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de código tensix-bfp-gptq v0.1.0: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Herramientas (pack_tensix.py, verify_grid.py): https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0/tools
- Documentación Tenstorrent: https://docs.tenstorrent.com
- Licencia Llama 3.2: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-Tenstorrent-Tensix/blob/main/LICENSE
