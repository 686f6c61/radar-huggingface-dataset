# nnopt-dev/Ternary-Bonsai-2.5-27B-OpenCL

## Resumen

Ternary-Bonsai-2.5-27B-OpenCL es un port de inferencia en OpenCL del modelo Ternary-Bonsai-2.5-27B de Prism ML, publicado por nnopt-dev. No es un modelo entrenado desde cero, sino un repositorio que contiene un runtime propio en C++ y kernels OpenCL C (sin llama.cpp) junto con los pesos del modelo reempaquetados a base-3 para ejecutarse en la GPU Adreno 840 de un Samsung Galaxy S26+ (Snapdragon 8 Elite Gen 5, SM8850) bajo Android 16.

El modelo base es un transformer de 27.000 millones de parámetros con pesos ternarios (cuantización Q2_0), lo que reduce el peso empaquetado a 6,22 GB en la variante con MTP y 6,40 GB en la variante simple. La relevancia del repositorio es la demostración de inferencia de un modelo de 27B completamente en un dispositivo móvil, con 14,9 tokens/s de decodificación usando decodificación especulativa con la cabeza MTP del propio modelo y 7,16 tokens/s en decodificación greedy simple.

El repositorio incluye dos carpetas: `sm8850-gpu-q2_0-mtp/` (decodificación especulativa, 2 borradores por pasada) y `sm8850-gpu-q2_0/` (greedy, un token por pasada). La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con pesos ternarios (base-3 empaquetado), cabeza MTP en la variante especulativa |
| Parametros totales | 27B (segun nombre del modelo) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_0 ternario reempaquetado a base-3 (1,75 bpw en MTP; 1,875 bpw en simple), activaciones Q8_0 con productos punto int8, acumulacion fp32, KV en fp16; capa MTP en Q4_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.tqb` (ternario empaquetado, 6,22 GB MTP / 6,40 GB simple) y `tokenizer.tkb`; origen GGUF (`Ternary-Bonsai-2.5-27B-Q2_0-mtp.gguf` y `Ternary-Bonsai-2.5-27B-Q2_0.gguf`) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 27B con pesos ternarios Q2_0 producido por Prism ML. La variante MTP incorpora una capa de predicción multi-token (MTP) en el propio GGUF, cuantizada en Q4_0, que actúa como borrador en decodificación especulativa: propone 2 tokens por pasada y el modelo completo los verifica en una sola pasada, aceptando un borrador solo si la decodificación greedy elegiría el mismo token. El resultado es idéntico a la salida greedy del modelo.

El port de nnopt reempaqueta los pesos ternarios originales a base-3 sin pérdida (1,75 bpw con MTP, 1,875 bpw sin MTP), usa activaciones Q8_0 con productos punto int8 y acumulación fp32, y mantiene la caché KV en fp16. El runtime es un host C++ propio con kernels OpenCL C, sin dependencia de llama.cpp. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto a partir de texto (modalidad text -> text).
- Decodificación greedy determinista, con y sin decodificación especulativa mediante la cabeza MTP.
- Ejecución completamente en dispositivo (on-device) en GPU Adreno bajo Android, sin conexión a red.
- Aplicación de demostración Edgi (Google Play) que permite chat y consultas sobre fotos adjuntas con el modelo en el teléfono.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo en la información disponible.

## Casos de uso

- Asistentes conversacionales offline en móvil: el modelo se ejecuta íntegramente en la GPU Adreno 840 con ~7 GB de memoria disponible, lo que permite chat sin conexión en un Galaxy S26+ con 14,9 tokens/s en modo MTP.
- Aplicaciones de privacidad estricta: al no requerir red ni servidor, encaja en escenarios donde los datos del usuario no pueden salir del dispositivo (salud, finanzas personales, notas privadas).
- Prototipado de IA generativa en Android: el repositorio sirve como referencia para portar modelos ternarios a OpenCL y medir latencia real en hardware móvil.
- Evaluación de decodificación especulativa en dispositivos: la comparativa MTP (14,9 tokens/s) frente a greedy simple (7,16 tokens/s) permite estudiar el impacto de la cabeza MTP en hardware móvil.
- Investigación sobre cuantización ternaria: los pesos base-3 a 1,75-1,875 bpw con 99,7-99,8 % de acuerdo de siguiente token frente a llama.cpp son un caso de estudio de precisión efectiva.
- Integración en apps Android mediante adb y scripts (`fetch.sh`, `deploy.sh`, `run.sh`): útil para equipos que quieran empaquetar el modelo en un pipeline de despliegue móvil reproducible.
- Análisis de imágenes en dispositivo: la app Edgi permite adjuntar una foto y preguntar sobre ella de forma local, aunque la model card del port solo declara modalidad text -> text.

## Benchmarks y rendimiento

Resultados verificados en un Samsung Galaxy S26+ (Snapdragon 8 Elite Gen 5, Adreno 840, Android 16):

| Metrica | MTP (`sm8850-gpu-q2_0-mtp`) | Plain (`sm8850-gpu-q2_0`) |
|---|---|---|
| Decode | 14,9 tokens/s (mediana de 5 ejecuciones de 128 tokens) | 7,16 tokens/s |
| Decode sostenido | 14,39 tokens/s durante 10 minutos | No disponible |
| Prefill | No disponible | 17,7 tokens/s |
| Time to first token | 3,0 s (prompt de 77 tokens) | 4,35 s |
| Tiempo de carga | 6,2-6,4 s | 6,57 s |
| Acuerdo de siguiente token | 99,7 % (umbral >= 98,0 %) | 99,8 % (umbral >= 98,0 %) |
| Pruebas de correccion | 5 de 5 en 12 casos | Comprobacion completa superada |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria disponible en dispositivo: ~7 GB (verificado en Galaxy S26+).
- Almacenamiento libre: ~6,5 GB para los pesos empaquetados.
- GPU: Adreno 840 (Snapdragon 8 Elite Gen 5, SM8850) en el dispositivo probado; no se garantiza compatibilidad con otras Adreno.
- No cabe en GPU de consumo de escritorio mediante este runtime, que está orientado a Android/OpenCL móvil.
- Despliegue: runtime propio C++ + OpenCL C con scripts `fetch.sh`, `deploy.sh` y `run.sh` vía adb; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI en este repositorio.
- Recompilación: Linux x86-64 o macOS arm64 con git, curl, python3 (venv), unzip y ~20 GB de disco libre.
- Latencia y throughput: ver tabla de benchmarks (TTFT 3,0 s en MTP; decode 14,9 tokens/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en dispositivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary-Bonsai-2.5-27B-OpenCL (este) | 27B | No disponible | 14,9 tokens/s decode en Galaxy S26+ (MTP) | Apache 2.0 | Hugging Face (694 descargas) |
| prism-ml/Ternary-Bonsai-2.5-27B-GGUF | 27B | No disponible | No disponible en la informacion | No disponible | Hugging Face (modelo base) |
| Modelos Bonsai mas pequenos (app Edgi) | No disponible | No disponible | No disponible | No disponible | Google Play (app Edgi) |

No se dispone de datos de benchmarks comparativos frente a otros modelos de la misma categoria en la información proporcionada.

## Limitaciones y advertencias

- El repositorio es un port de inferencia, no un modelo nuevo: la calidad del modelo depende íntegramente de prism-ml/Ternary-Bonsai-2.5-27B-GGUF.
- Solo se ha verificado en un Samsung Galaxy S26+ con Adreno 840; otros dispositivos Adreno no están validados.
- La decodificación es greedy y determinista; no se documenta soporte de muestreo, temperatura ni top-p en el runtime.
- No se documentan capacidades de tool calling, agentes ni multilingüismo; asumir su ausencia en producción.
- No hay datos sobre sesgos, alucinación ni composición del dataset de entrenamiento en la información disponible.
- La licencia Apache 2.0 se declara en el repositorio, pero conviene verificar la licencia del modelo base antes de uso comercial.
- El modelo base es de Prism ML; el port OpenCL es trabajo de nnopt (trabajos NN-98EC44 y NN-0753C1).
- Requiere adb y scripts específicos; no es un despliegue estándar de llama.cpp ni de servidores de inferencia.
- El tamaño del repo (12,6 GB) incluye pesos y binarios; el peso efectivo por variante es de ~6,2-6,4 GB.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nnopt-dev/Ternary-Bonsai-2.5-27B-OpenCL
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Carpeta MTP: https://huggingface.co/nnopt-dev/Ternary-Bonsai-2.5-27B-OpenCL/tree/main/sm8850-gpu-q2_0-mtp
- Carpeta plain: https://huggingface.co/nnopt-dev/Ternary-Bonsai-2.5-27B-OpenCL/tree/main/sm8850-gpu-q2_0
- Sitio de nnopt: https://nnopt.dev
- App Edgi en Google Play: https://play.google.com/store/apps/details?id=com.edgi.app&utm_source=huggingface&utm_medium=model_card&utm_campaign=ternary-bonsai-2.5-27b
