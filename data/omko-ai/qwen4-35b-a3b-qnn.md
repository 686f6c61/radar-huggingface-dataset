# omko-ai/Qwen4-35B-A3B-QNN

## Resumen

Qwen4-35B-A3B-QNN es una compilación cuantizada a 2 bits del modelo Qwen4-35B-A3B (35B parámetros, arquitectura MoE) desarrollada por omko-ai para ejecutarse en la NPU Hexagon de los teléfonos con Snapdragon 8 Elite Gen 5 (SM8850). El repositorio distribuye pesos en formato propietario (`weights.bin`) junto con código compilado por chip y el runtime `omko`, que se apoya en Qualcomm QAIRT 2.51.200 para la inferencia.

El modelo resuelve un problema concreto: ejecutar un MoE de 35B parámetros en un dispositivo móvil con solo 9,5 GB de memoria pico y 12,2 GB de tamaño de modelo (excluyendo la tabla de embeddings n-gram de 11,5 GB que comparten todas las builds). Alcanza 24,3 tokens/s en la NPU del Snapdragon 8 Elite Gen 5, con un 86,9% de coincidencia en el token top y una KLD media de 0,189 frente al modelo original, métricas que lo sitúan por delante de otras builds de 2 bits como las de bartowski, Unsloth o ISTA en la comparativa publicada por el autor.

Es relevante porque demuestra que la cuantización agresiva a 2 bits combinada con compilación específica para NPU permite llevar modelos de razonamiento de escala 35B a hardware de consumo móvil, algo que hasta ahora requería GPUs de escritorio o servidores. La contrapartida es que la build es solo texto (el original acepta imágenes), limita el contexto a 16.384 tokens y depende de un runtime propietario de Qualcomm que no se redistribuye.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) transformer, según el modelo base Qwen4-35B-A3B |
| Parametros totales | 35B (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens |
| Tipos de cuantizacion | 2 bits (omko-2bit) |
| Idiomas soportados | no disponible |
| Licencia | OOML (license: other, license_name: ooml) |
| Formato de pesos | `weights.bin` (formato propietario de Omko) + código compilado por chip; runtime QAIRT 2.51.200 |

Datos adicionales de despliegue:

| Parametro | Valor |
|---|---|
| Tamano del modelo | 12,2 GB (sin la tabla de embeddings n-gram de 11,5 GB) |
| Memoria pico | 9,5 GB |
| Tamano del repo | 24,4 GB |
| Hardware objetivo | Snapdragon 8 Elite Gen 5 (SM8850), NPU Hexagon |
| Runtime | QAIRT 2.51.200 |
| Sistema | Android, con ordenador Linux, macOS o Windows y `adb` |
| Primer token | 18,31 s para un prompt de 2.000 tokens |
| Velocidad de generacion | 24,3 tokens/s |
| Entrada | Solo texto (el original tambien acepta imagenes) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) de 35B parámetros totales desarrollado por el equipo Qwen. Esta build concreta no reentrena el modelo: aplica una receta de cuantización propia denominada Omko Fit v1 que comprime los pesos a 2 bits y los compila para la NPU Hexagon del Snapdragon 8 Elite Gen 5 mediante QAIRT 2.51.200. Los pesos (`weights.bin`) son compartidos entre chips; cada chip aporta únicamente su código compilado.

El autor publica métricas de fidelidad frente al modelo original: coincidencia del token top del 86,9% y KLD media de 0,189, medidas que compara con seis builds de baja precisión de otros publicadores. La build de omko-2bit ocupa 12,2 GB y obtiene la mejor KLD de la tabla (0,189), empatada en la práctica con Unsloth UD-IQ2_S (0,185) y por delante de bartowski IQ2_XS (0,421). No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens, ni si hubo RLHF o DPO, ya que la model card de esta build no los detalla.

## Capacidades

- Generación de texto conversacional en modo chat, con el pipeline `text-generation` y la etiqueta `conversational`.
- Razonamiento y generación de código heredados del modelo base Qwen4-35B-A3B (no se detallan capacidades específicas en la model card de esta build).
- Entrada solo texto: la build QNN no procesa imágenes, a diferencia del modelo original.
- Soporte multilingüe: no disponible (la model card no lista idiomas).
- No se menciona soporte de tool calling, function calling, agentes ni modo de razonamiento explícito en la información disponible.
- Ejecución local en NPU móvil mediante el runtime `omko` y QAIRT 2.51.200.

## Casos de uso

- Asistente conversacional offline en móvil: el modelo corre íntegramente en la NPU del Snapdragon 8 Elite Gen 5 con 9,5 GB de memoria pico, lo que permite un asistente de chat sin conexión ni envío de datos a la nube, adecuado para escenarios de privacidad.
- Generación de texto en aplicaciones Android integradas: mediante el runtime `omko` y `adb`, un desarrollador puede embeber el modelo en una app o en un flujo de pruebas en dispositivo para generar respuestas, resúmenes o borradores con 24,3 tokens/s.
- Evaluación de cuantización a 2 bits en investigación: la tabla comparativa publicada (KLD media, coincidencia de token top) sirve como referencia para estudiar el impacto de la cuantización agresiva en modelos MoE de 35B frente a builds IQ2 de bartowski, Unsloth o ISTA.
- Prototipado de inferencia en NPU: el repositorio incluye el runtime, el paquete `omko` y `omko doctor` para diagnosticar problemas de conexión con el teléfono, lo que lo hace útil para probar pipelines de despliegue en Hexagon antes de llevar un modelo a producción móvil.
- Procesamiento de prompts de hasta 16.384 tokens en dispositivo: útil para resumir documentos largos o mantener conversaciones multi-turno extensas en el propio teléfono, aunque el primer token tarda 18,31 s con un prompt de 2.000 tokens.
- Comparación de builds para selección de despliegue: el autor publica también una build GGUF para llama.cpp en GPUs, CPUs y Macs, lo que permite al desarrollador elegir entre NPU móvil (esta build) y escritorio según el hardware disponible.

## Benchmarks y rendimiento

La model card no incluye benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Publica una comparativa de fidelidad y velocidad entre builds de 2 bits del mismo modelo base:

| Build | Tamano (GB) | Coincidencia token top | KLD media | Velocidad (tok/s) |
|---|---|---|---|---|
| bartowski IQ2_XS | 12,1 | 80,3% | 0,421 | no disponible |
| omko-2bit (esta build) | 12,2 | 86,9% | 0,189 | 24,3 |
| Unsloth UD-IQ2_XS | 13,0 | 85,5% | 0,223 | 0,8 |
| ISTA IQ2_S | 13,4 | 84,8% | 0,274 | no disponible |
| bartowski IQ2_M | 14,0 | 83,6% | 0,310 | no disponible |
| Unsloth UD-IQ2_S | 14,0 | 86,8% | 0,185 | no disponible |
| ISTA Q2_K_XL | 14,5 | 86,8% | 0,212 | no disponible |

Los tamaños excluyen la tabla de embeddings n-gram de 11,5 GB que llevan todas las builds. Además, la model card reporta 18,31 s hasta el primer token para un prompt de 2.000 tokens y 24,3 tokens/s de generación en la NPU del Snapdragon 8 Elite Gen 5.

## Requisitos de hardware

- VRAM/memoria: 9,5 GB de memoria pico en el dispositivo; el modelo ocupa 12,2 GB (más 11,5 GB de tabla de embeddings n-gram compartida). El repositorio completo pesa 24,4 GB.
- GPU/NPU recomendada: NPU Hexagon del Snapdragon 8 Elite Gen 5 (SM8850). No está pensado para GPUs de escritorio; para GPUs, CPUs y Macs el autor ofrece la build GGUF en `omko-ai/Qwen4-35B-A3B-llama_cpp-GGUF`.
- No cabe en GPU de consumo en esta build: el formato `weights.bin` y el código compilado son específicos para Hexagon y requieren QAIRT 2.51.200.
- Opciones de despliegue: runtime `omko` (paquete pip `omko-0.6.2-py3-none-any.whl`), QAIRT 2.51.200 de Qualcomm, teléfono Android con depuración USB activada y ordenador con `adb`; para otras plataformas, la build GGUF con llama.cpp.
- Latencia y throughput: 24,3 tokens/s de generación; 18,31 s hasta el primer token con un prompt de 2.000 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (KLD / tok/s) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-QNN (esta build) | 35B MoE | 16.384 | KLD 0,189 / 24,3 tok/s | OOML | Hugging Face, requiere QAIRT |
| Qwen4-35B-A3B-llama_cpp-GGUF (omko-ai) | 35B MoE | no disponible | no disponible | no disponible | Hugging Face, llama.cpp |
| Qwen4-35B-A3B (original) | 35B MoE | no disponible | referencia | no disponible | Hugging Face, texto e imagen |
| Unsloth UD-IQ2_S (build de 2 bits) | 35B MoE | no disponible | KLD 0,185 / no disponible | no disponible | GGUF, 14,0 GB |
| bartowski IQ2_XS (build de 2 bits) | 35B MoE | no disponible | KLD 0,421 / no disponible | no disponible | GGUF, 12,1 GB |

La comparativa se limita a builds del mismo modelo base; no se dispone de datos de modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 2 bits introduce degradación: la coincidencia del token top es del 86,9% y la KLD media de 0,189 frente al original, por lo que puede haber divergencias en tareas sensibles a la precisión.
- Solo entrada de texto: no procesa imágenes, a diferencia del modelo base Qwen4-35B-A3B.
- Contexto limitado a 16.384 tokens, inferior al de muchas implementaciones del modelo original.
- Dependencia de QAIRT 2.51.200 de Qualcomm, cuya licencia no permite redistribuirlo; el usuario debe descargarlo por separado desde Qualcomm Software Center.
- Licencia OOML (license: other): deben revisarse las restricciones de uso comercial en el archivo LICENSE del repositorio antes de desplegar en producción.
- Requiere hardware muy específico (Snapdragon 8 Elite Gen 5 / SM8850) y un flujo con `adb` y depuración USB; no es portable a otros dispositivos sin la build GGUF.
- Riesgo de alucinación inherente a los modelos generativos, no cuantificado en la model card.
- Sesgos conocidos e idiomas soportados: no disponible en la información proporcionada.
- El primer token tarda 18,31 s con un prompt de 2.000 tokens, lo que limita la interactividad en prompts largos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/omko-ai/Qwen4-35B-A3B-QNN
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build GGUF para llama.cpp: https://huggingface.co/omko-ai/Qwen4-35B-A3B-llama_cpp-GGUF
- Equipo Qwen: https://huggingface.co/Qwen
- Qualcomm Software Center (QAIRT): https://softwarecenter.qualcomm.com/
- Receta Omko Fit v1 y changelog: https://huggingface.co/spaces/omko-ai/README/blob/main/README.md#changelog
