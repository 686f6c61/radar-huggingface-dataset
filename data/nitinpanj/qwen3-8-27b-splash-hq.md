# nitinpanj/Qwen3.8-27B-Splash-HQ

## Resumen

Qwen3.8-27B-Splash-HQ es un paquete de pesos de 8 bits nativos del modelo Qwen3.8-27B, empaquetado por el desarrollador independiente nitinpanj en el formato propietario `splash-packed-q8` (schema_version 5) para su ejecución optimizada sobre Apple Silicon mediante Metal. No se trata de un modelo entrenado desde cero, sino de una redistribución cuantizada y verificada de los pesos de Qwen3.8-27B con las cabezas de Multi-Token Prediction (MTP) incluidas, orientada a decodificación especulativa de alto rendimiento en hardware de Apple.

El paquete incluye 81 archivos que cubren todas las capas del modelo objetivo, embeddings, cabeza de salida, modelo borrador (draft), modelo de visión, tokenizador y manifiesto, todos verificados según el autor. La propuesta de valor es doble: por un lado, preserva los pesos en 8 bits sin compresión adicional (formato de tiles `MDFL0008`), manteniendo la precisión del modelo original; por otro, aprovecha el pipeline de kernels Metal compilados de Splash para acelerar la inferencia mediante verificación especulativa con las cabezas MTP.

Es relevante ahora porque el runtime oficial de Splash 1.0 (`incoai/splash`) solo reconoce formatos de 4 bits, por lo que este paquete requiere un fork específico habilitado para Q8. El autor reporta 36,9 tok/s en decodificación (pico de 54,8) sobre un Apple M-series con 64 GiB, lo que supone una aceleración de 3,73x frente a la inferencia autorregresiva estándar con MLX o llama.cpp en el mismo hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.8-27B) con cabezas Multi-Token Prediction (MTP); 64 capas |
| Parametros totales | 27B (según denominación del modelo base; no se detalla el desglose exacto) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits nativo sin compresión adicional (tiles `MDFL0008`, formato `splash-packed-q8`, schema_version 5) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | `splash-packed-q8` (paquete propietario de Splash); no compatible con safetensors ni GGUF estándar |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.8-27B, un transformer denso de 64 capas según la model card. Sobre esta base, el paquete incorpora cabezas de Multi-Token Prediction (MTP), que permiten predecir varios tokens futuros en paralelo y sirven como mecanismo de borrador para decodificación especulativa. El runtime de Splash verifica las predicciones del borrador con los kernels Metal compilados, aceptando o rechazando candidatos según la distribución del modelo objetivo.

Los pesos se almacenan en 8 bits nativos con tiles sin compresión adicional, lo que según el autor preserva el razonamiento asociativo exacto del modelo original. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; estos datos corresponden al modelo base Qwen3.8-27B y no se detallan en la model card de este paquete. La innovación técnica destacable es el propio pipeline de decodificación especulativa con MTP sobre Metal, junto con el formato de empaquetado Q8 que el runtime oficial de Splash aún no soporta.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento asociativo y multi-paso, preservado por el empaquetado en 8 bits sin compresión.
- Decodificación especulativa mediante cabezas MTP, con verificación en kernels Metal.
- Inclusión de modelo de visión en el paquete, lo que sugiere capacidades multimodales (no se detalla su alcance en la model card).
- Servido mediante API compatible con OpenAI en `http://127.0.0.1:8000/v1`.
- Integración con agentes de codificación, mencionándose explícitamente Oh My Pi (OMP).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Evaluación de modelos en Apple Silicon: el paquete está diseñado para medir el rendimiento de Qwen3.8-27B en 8 bits sobre chips M-series con 64 GiB, comparando esquemas de decodificación especulativa frente a inferencia autorregresiva.
- Asistentes de codificación en local: la model card documenta la conexión con Oh My Pi (OMP) y con cualquier cliente compatible con OpenAI, lo que permite usar el modelo como backend de un agente de programación en una estación de trabajo Mac.
- Investigación en decodificación especulativa: las cabezas MTP y el pipeline de verificación Metal permiten estudiar el equilibrio entre velocidad y fidelidad de muestreo con distintos esquemas de borrador.
- Prototipado de aplicaciones multilingües en inglés y chino: el modelo cubre ambos idiomas, adecuado para herramientas internas de traducción o generación de contenido en esos mercados.
- Procesamiento de documentos con componente visual: la presencia de un modelo de visión en el paquete sugiere escenarios de comprensión de imágenes o documentos escaneados, aunque el alcance no está detallado.
- Despliegue de bajo coste en hardware de consumo: al ejecutarse en un Mac con 64 GiB de memoria unificada, evita el coste de GPU dedicadas para cargas de inferencia moderadas.
- Reproducción de benchmarks: el repositorio `splash-plus` incluye scripts de evaluación y logs JSON en crudo, útil para validar resultados de rendimiento de forma independiente.

## Benchmarks y rendimiento

Datos reportados por el autor sobre Apple M-series con 64 GiB de memoria:

| Modelo / motor | Formato | Esquema especulativo | Decodificación (tok/s) | Aceleración vs AR |
|---|---|---|---|---|
| Qwen3.8-27B-Splash-HQ | 8 bits nativo | Splash Metal MTP | 36,9 (pico 54,8) | 3,73x |
| Splash-Q8 | 8 bits transcodificado | Splash Metal MTP | 36,5 (pico 52,7) | 3,69x |
| Splash-Q4 | 4 bits | Splash Metal MTP | 60,7 (pico 83,3) | 6,13x |
| MTPLX-Optimized-Quality | 8 bits | MTPLX DraftCore D3 | 26,5 (pico 28,8) | 2,68x |
| MLX-Community 8bit | 8 bits | Ninguno (autorregresivo) | 9,9 | 1,00x |
| llama.cpp Q8_0 GGUF | Q8_0 | Ninguno (autorregresivo) | 9,9 | 1,00x |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Memoria: el repositorio ocupa 30,8 GB, por lo que se recomienda un equipo con al menos 64 GiB de memoria unificada, tal como indica el autor en sus pruebas.
- GPU: Apple Silicon M-series con soporte Metal; no se contemplan GPU NVIDIA ni AMD en la documentación.
- Cabe en GPU de consumo: sí, en Macs con memoria unificada suficiente (64 GiB); no se menciona compatibilidad con RTX 4090 u otras GPU dedicadas.
- Despliegue: exclusivamente mediante el fork Q8 del runtime Splash (`github.com/npanj/splash`, rama `q8`), compilado con `make -j4` y servido con `./splash serve`. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- API: servidor compatible con OpenAI en el puerto 8000.
- Latencia y throughput: 36,9 tok/s de decodificación en promedio y 54,8 tok/s de pico según el autor; no se reportan métricas de prefill ni de latencia de primera token.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Rendimiento (tok/s en M-series 64 GiB) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.8-27B-Splash-HQ | 27B | No disponible | splash-packed-q8 | 36,9 (pico 54,8) | Apache 2.0 | Hugging Face, requiere fork Q8 de Splash |
| Splash-Q8 | 27B | No disponible | 8 bits transcodificado | 36,5 (pico 52,7) | Apache 2.0 | Runtime Splash estándar |
| Splash-Q4 | 27B | No disponible | 4 bits | 60,7 (pico 83,3) | Apache 2.0 | Runtime Splash estándar |
| MLX-Community 8bit | 27B | No disponible | 8 bits MLX | 9,9 | Apache 2.0 | Hugging Face, MLX |
| llama.cpp Q8_0 GGUF | 27B | No disponible | GGUF Q8_0 | 9,9 | Apache 2.0 | Hugging Face, llama.cpp |

La comparativa se limita al rendimiento de decodificación en el mismo hardware; no hay datos de calidad comparada entre estas variantes en la información disponible.

## Limitaciones y advertencias

- Incompatibilidad con el runtime oficial: Splash 1.0 (`incoai/splash`) rechaza los paquetes Q8 con el error "repository is not a supported Splash runtime package"; es obligatorio usar el fork `npanj/splash` rama `q8`.
- Ecosistema muy restringido: no funciona con vLLM, llama.cpp, Ollama, TGI ni MLX; solo con el runtime Splash Q8 sobre Metal.
- Plataforma única: diseñado exclusivamente para Apple Silicon; no hay soporte para GPU NVIDIA, AMD ni CPU convencional.
- Idiomas limitados: solo inglés y chino; no se declara soporte de castellano ni de otros idiomas.
- Contexto desconocido: la model card no especifica la longitud de contexto, lo que impide planificar cargas con ventanas largas.
- Riesgo de alucinación: no se documentan evaluaciones de fidelidad ni de sesgo; al ser una redistribución de pesos del modelo base, hereda los sesgos de este, que no se detallan.
- Licencia Apache 2.0: permite uso comercial, pero el formato de empaquetado y el runtime asociado son desarrollos independientes del autor del paquete, no del equipo de Qwen.
- Madurez: 30 descargas y 9 likes en el momento de la consulta, con creación en septiembre de 2026; se trata de un artefacto reciente y de nicho, sin validación independiente conocida más allá de los logs del propio autor.
- Verificación: el autor afirma que los 81 archivos están completos y verificados, pero no se dispone de comprobaciones de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/nitinpanj/Qwen3.8-27B-Splash-HQ
- Fork Q8 del runtime Splash: https://github.com/npanj/splash/tree/q8
- Repositorio de benchmarks y scripts: https://github.com/npanj/splash-plus
- Runtime Splash oficial: https://github.com/incoai/splash
