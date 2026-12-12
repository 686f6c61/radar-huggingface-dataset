# tesseract-rat/tesseract_100M_prerelease

## Resumen

Tesseract 100M prerelease es un modelo de lenguaje conversacional experimental de tipo chat, desarrollado por el usuario tesseract-rat para la aplicación Android Tesseract. Se distribuye como pesos GGUF cuantizados (Q4_0 y Q8_0) y está pensado para ejecutarse en el dispositivo (on-device) sobre CPU mediante una bifurcación específica de llama.cpp. Con 104.732.928 parámetros, es un modelo muy pequeño orientado a pruebas de infraestructura más que a uso productivo.

El propio autor lo describe como una prueba de pipeline y no como un asistente útil: la fase de ajuste supervisado (SFT-150) está infraentrenada y produce texto incoherente o repetitivo. Emplea una arquitectura propietaria denominada `tesseract` (modelo de estado recurrente) que requiere una bifurcación concreta del motor llama.cpp para cargarse, y una plantilla de chat ChatML orientada a objetos donde `other` representa al usuario y `self` a Tessa.

Su relevancia es limitada y acotada al ecosistema de la app Tesseract: sirve como banco de pruebas para validar el manifiesto de modelos, la verificación de arquitectura y el flujo de descarga e importación en Android. Existe un checkpoint posterior (RAT_100M_tessa-sft-v2_111k_1k_prerelease) con mejor pérdida de validación (CE 4,475 frente a 4,984), lo que confirma el carácter preliminar de esta versión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `tesseract` (modelo de estado recurrente; requiere fork de llama.cpp) |
| Parametros totales | 104.732.928 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (entrenado a 2k con una cola corta de 4k) |
| Tipos de cuantizacion | Q4_0 y Q8_0 (GGUF) |
| Idiomas soportados | en (inglés) |
| Licencia | tessa-research-preview (license: other) |
| Formato de pesos | GGUF (safetensors como dato de parámetros) |

## Arquitectura y entrenamiento

La arquitectura es propietaria y se identifica como `tesseract`, descrita por el autor como un modelo de estado recurrente. No es un transformer estándar y no se puede cargar con llama.cpp convencional: exige la bifurcación ml-lab/llama.cpp. La plantilla de chat es un ChatML orientado a objetos, con `other` para el turno del usuario y `self` para Tessa.

El entrenamiento corresponde a una base de 100M parámetros ajustada con 150 pasos de SFT (fase denominada SFT-150), que el autor califica explícitamente de infraentrenada. No se especifican el número de tokens de preentrenamiento, la composición del dataset ni el uso de RLHF o DPO. El checkpoint posterior del mismo autor (111k pasos de base + 1k de SFT) alcanza una pérdida de validación de 4,475 frente a 4,984 de esta versión, lo que da una medida cuantitativa de la brecha de calidad.

## Capacidades

- Generación de texto conversacional en inglés, con plantilla ChatML de dos roles (`other`/`self`).
- Ejecución on-device en Android sobre CPU (`arm64-v8a`), con compilación posible para `x86_64`.
- Carga mediante llama.cpp con la bifurcación tesseract, incluyendo verificación de `general.architecture`, tamaño y SHA256 por parte de la app.
- Cuantización integrada en dos variantes (Q4_0 para móvil por defecto, Q8_0 como opción de calidad).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidad multilingüe: únicamente inglés.

## Casos de uso

- Validación del pipeline de modelos en la app Tesseract: sirve para probar el flujo de descarga, importación y verificación de manifiesto (arquitectura, tamaño, SHA256) antes de cargar un modelo en Android.
- Pruebas de integración del motor: permite comprobar que la bifurcación ml-lab/llama.cpp carga correctamente la arquitectura `tesseract` en `arm64-v8a` y en `x86_64`.
- Benchmark de cuantización en dispositivo: comparar Q4_0 (78.744.160 bytes) frente a Q8_0 (115.903.072 bytes) en términos de tamaño, velocidad de carga y consumo de memoria en un teléfono.
- Desarrollo de la interfaz conversacional: validar la plantilla ChatML orientada a objetos (`other`/`self`) en la UI de chat de la app.
- Reproducción de experimentos de investigación: estudiar el comportamiento de un modelo de estado recurrente de 100M parámetros con contexto de 2k en entornos de recursos muy limitados.
- Docencia y demostración de despliegue on-device: ejemplo mínimo de inferencia en CPU con llama-cli para ilustrar el ciclo completo de un modelo GGUF en Android.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato cuantitativo de calidad es la pérdida de validación (CE 4,984) frente al checkpoint posterior (CE 4,475), que indica un ajuste deficiente en esta versión.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está diseñado para CPU. El consumo de memoria en RAM ronda los 79 MB con Q4_0 y los 116 MB con Q8_0, más el overhead del runtime.
- GPU recomendadas: no disponible; no se documenta soporte de GPU.
- Cabe en cualquier GPU consumer y en cualquier teléfono Android moderno, dado su tamaño inferior a 120 MB.
- Opciones de despliegue: llama.cpp con la bifurcación ml-lab/llama.cpp (llama-cli), y la app Android Tesseract mediante descarga o importación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tesseract 100M prerelease | 104.732.928 | 2048 | tessa-research-preview | GGUF (Q4_0, Q8_0) | Modelo de estado recurrente, requiere fork; SFT infraentrenado |
| RAT_100M_tessa-sft-v2_111k_1k_prerelease | no disponible | no disponible | no disponible | GGUF (Q4_0, Q8_0, F16) | Checkpoint posterior del mismo autor; CE 4,475 frente a 4,984 |
| Alternativas de 100M-150M tipo transformer | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

## Limitaciones y advertencias

- Modelo explícitamente infraentrenado: se esperan fugas de tokens especiales, texto incoherente y divagaciones; no es un asistente funcional.
- Sin filtro de seguridad en la compilación M1; el autor advierte de no usarlo como oráculo.
- Solo inglés; contexto limitado a 2048 tokens (con cola corta de 4k).
- Licencia `tessa-research-preview` con términos de redistribución no definitivos: es necesario contactar con el propietario antes de replicar el modelo o usarlo comercialmente.
- No es compatible con llama.cpp estándar: requiere la bifurcación ml-lab/llama.cpp, lo que limita su portabilidad a otras herramientas (vLLM, TGI, Ollama).
- Riesgo de alucinación elevado por el escaso ajuste y el tamaño reducido; no apto para producción.
- Sesgos conocidos: no documentados, pero previsibles en un modelo de este tamaño y con datos no especificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tesseract-rat/tesseract_100M_prerelease
- Checkpoint posterior: https://huggingface.co/tesseract-rat/RAT_100M_tessa-sft-v2_111k_1k_prerelease
- Colección de previews: https://huggingface.co/collections/tesseract-rat/preview
- App Android: https://git.pvlb.dev/android/tesseract
- Bifurcación del motor llama.cpp: https://git.pvlb.dev/ml-lab/llama.cpp
