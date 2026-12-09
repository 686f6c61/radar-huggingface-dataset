# stratus-labs/nocturne-v1-mini

## Resumen

Nocturne v1 Mini es un clasificador de audio bioacústico desarrollado por stratus-labs, concebido como el estudiante destilado del modelo `nocturne-v1-teacher` (un Audio Spectrogram Transformer de 86M de parámetros). Su propósito es identificar hasta 2.182 especies en grabaciones de paisaje sonoro, con especial énfasis en taxones no aviares (ortoópteros, cicádidos, anfibios) que los sistemas convencionales como BirdNET apenas cubren. Con solo 9,4M de parámetros, está diseñado para inferencia en CPU y dispositivos de borde.

El modelo emplea un backbone EfficientNet-B1 (vía `timm`) sobre imágenes log-mel de 128 bandas extraídas de ventanas de 10 segundos a 16 kHz, con una cabeza lineal multi-etiqueta entrenada con BCE sobre un vocabulario de 2.182 especies. La destilación desde el teacher AST preserva —e incluso supera ligeramente— la calidad de ranking del profesor en el conjunto de test congelado (mAP 0,161 frente a 0,150), a una novena parte del tamaño y con una latencia de 21 ms por clip de 10 segundos en un Apple M4 Max.

Su relevancia actual radica en la monitorización acústica pasiva de biodiversidad: permite desplegar vigilancia continua de insectos y anfibios en hardware de bajo consumo (Raspberry Pi 5, grabadoras embebidas), un nicho donde los modelos de audio generalistas y los especializados en aves no rinden. La licencia CC-BY-4.0 de los pesos y Apache-2.0 del código facilitan su adopción en conservación y agricultura.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | EfficientNet-B1 (timm) con entrada log-mel de 1 canal; cabeza lineal multi-etiqueta |
| Parámetros totales | 9.398.486 (~9,4M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada fija de 10 s de audio a 16 kHz → imagen log-mel de 128 bandas) |
| Tipos de cuantización | no disponible (entrenado en bf16; inferencia en fp32 o bf16) |
| Idiomas soportados | en (etiquetas de especies en inglés) |
| Licencia | CC-BY-4.0 (pesos); Apache-2.0 (código) |
| Formato de pesos | safetensors (`model.safetensors`), cargador standalone en `model.py` |

## Arquitectura y entrenamiento

El modelo es una red convolucional EfficientNet-B1 adaptada a clasificación de audio: la forma de onda mono de 10 segundos a 16 kHz se transforma en un espectrograma log-mel de 128 bandas que alimenta el backbone, y una capa lineal produce logits independientes para cada una de las 2.182 especies (formulación multi-etiqueta, apropiada porque en un paisaje sonoro pueden coexistir varios cantos simultáneos). Se destila desde un teacher AST de 86M de parámetros mediante una pérdida combinada: `0,2 * KL(sigmoid(teacher/T=1), sigmoid(student/T=1)) + 0,8 * BCE(student, hard_labels)`, donde el término BCE sobre etiquetas duras domina y la temperatura se fija en 1 para no aplanar las distribuciones Bernoulli del objetivo multi-etiqueta.

El entrenamiento usó AdamW con learning rate 1e-3, schedule coseno y weight decay 0,01, durante 30 épocas con selección del mejor checkpoint por macro-F1 de validación. Se aplicaron aumentos SpecAugment y MixUp (α=0,2), y un muestreador balanceado por clase con peso √frecuencia (el mismo del teacher). Los datos provienen de InsectSet459 e iNat-Sounds-2024, con 13.391 filas de validación y 13.710 de test. El cómputo fue una única NVIDIA GB10 (DGX Spark) en precisión mixta bf16. Se incluye un fichero `thresholds.json` con umbrales por clase calibrados sobre validación, cuya aplicación eleva el macro-F1 de test de 0,121 a 0,154.

## Capacidades

- Clasificación multi-etiqueta de audio en 2.182 especies, con vocabulario compartido con el teacher.
- Identificación de taxones no aviares: ortópteros, cicádidos y anfibios, con un rendimiento muy superior a BirdNET en esa franja (76,7% top-1 del teacher frente a 6,7% de BirdNET v2.4 en 300 clips no aviares).
- Procesamiento de grabaciones nocturnas y de paisaje sonoro continuo (passive acoustic monitoring).
- Salida de ranking con puntuaciones por especie y top-k configurable (`predict_file(..., top_k=5)`).
- Umbrales por clase calibrados para operar con precisión/recall ajustados por especie.
- Inferencia en CPU y Apple Silicon con presupuesto de tiempo real.
- No soporta tool calling, agentes, generación de texto, visión ni audio-texto: es un clasificador puro.

## Casos de uso

- Monitorización acústica pasiva en conservación: desplegar el modelo en grabadoras autónomas o Raspberry Pi 5 para inventariar ortópteros y anfibios durante la noche, con 21 ms por clip que permiten procesar horas de audio en minutos en CPU.
- Agricultura de precisión: detectar presencia y abundancia de insectos (plagas o indicadores) en parcelas mediante sensores acústicos de bajo coste, usando los umbrales calibrados por clase para reducir falsos positivos.
- Evaluación de biodiversidad en estudios de impacto ambiental: clasificar paisajes sonoros completos antes y después de una intervención, aprovechando el vocabulario de 2.182 especies y la capacidad multi-etiqueta para registrar especies coocurrentes.
- Vigilancia remota de anfibios en humedales: el modelo mantiene cierta generalidad en sitios no vistos (top-1 anuro de 0,313 en la columna diagnóstica de sitios nuevos), útil para coros de anuros estacionales donde no hay validación local.
- Bioacústica de escritorio para investigadores: cargar el checkpoint con `model.py` en un portátil sin GPU y etiquetar colecciones de grabaciones con `predict_file`, sustituyendo anotación manual.
- Detección de cambios fenológicos: ejecutar el clasificador sobre series temporales largas de un mismo punto de grabación para seguir la aparición estacional de especies concretas, gracias al bajo coste por clip.
- Complemento a pipelines basados en BirdNET: usar Nocturne Mini en la franja no aviar del espectro acústico, donde BirdNET cae al 6,7% de top-1, y reservar BirdNET para aves.

## Benchmarks y rendimiento

Resultados del arnés congelado, mismas 13.710 filas de test y mismo conjunto de 2.182 clases para todos los checkpoints:

| Checkpoint | Parámetros | macro-F1 test (calibrado) | mAP test | Top-1 anuro en sitio no visto | Latencia por clip de 10 s (M4 Max) |
|---|---|---|---|---|---|
| `v1` (teacher) | 86M | 0,1488 | 0,1498 | 0,544 | 225 ms |
| `mini` (este modelo) | 9,4M | 0,1542 | 0,1608 | 0,313 | 21 ms |
| `v1.2` (teacher) | 86M | 0,1511 | 0,1541 | 0,138 | 225 ms |

Desglose por split de este modelo:

| Split | Métrica | Umbral 0,3 | Calibrado por clase |
|---|---|---|---|
| val (13.391) | macro-F1 | 0,129 | 0,164 |
| val (13.391) | micro-F1 | 0,485 | 0,526 |
| val (13.391) | mAP | 0,163 | 0,163 |
| test (13.710) | macro-F1 | 0,121 | 0,154 |
| test (13.710) | micro-F1 | 0,490 | 0,512 |
| test (13.710) | mAP | 0,161 | 0,161 |

Comparación con BirdNET v2.4 en 300 clips no aviares aleatorios (top-1 de especie): BirdNET 6,7%; teacher Nocturne v1.1 76,7%; el mini iguala al teacher en mAP, por lo que se espera un top-1 similar.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp32 (9,4M de parámetros ≈ 38 MB de pesos); en bf16, unos 19 MB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: ninguna imprescindible; funciona en CPU. Para lotes grandes, cualquier GPU moderna (RTX 4090, A100, H100) aporta margen, aunque el cuello de botella es el preprocesado log-mel.
- Consumer GPU: sí, en todas, incluidas iGPU y Apple Silicon. Referencia medida: 21 ms por clip de 10 s en Apple M4 Max.
- Dispositivos de borde: Raspberry Pi 5, móvil y grabadoras embebidas, según el autor.
- Opciones de despliegue: cargador standalone `model.py` con torch, torchaudio, timm, safetensors y soundfile; carga estricta que falla ante claves ausentes o inesperadas. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de audio).
- Latencia y throughput: 21 ms por clip de 10 s en M4 Max; el resto de plataformas no está medido en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento no aviar | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nocturne v1 Mini | 9,4M | 10 s, log-mel 128 bandas | mAP test 0,161; top-1 anuro en sitio nuevo 0,313 | CC-BY-4.0 (pesos), Apache-2.0 (código) | Hugging Face, 34 descargas |
| Nocturne v1 (teacher) | 86M | 10 s, AST | mAP test 0,150; top-1 anuro en sitio nuevo 0,544 | no disponible en la información | Hugging Face |
| BirdNET v2.4 | no disponible | no disponible | top-1 no aviar 6,7% | no disponible | público |
| Nocturne v1.2 (teacher) | 86M | 10 s, AST | mAP test 0,154; top-1 anuro en sitio nuevo 0,138 | no disponible en la información | Hugging Face |

## Limitaciones y advertencias

- El macro-F1 absoluto es bajo (0,154 en test calibrado): el modelo es útil para ranking y cribado, no para identificación de alta confianza en todas las clases; el desequilibrio de 2.182 especies penaliza fuertemente la media macro.
- La columna de sitios no vistos es un diagnóstico con solo 2.209 filas y 5 clases puntuables, no comparable fila a fila entre modelos. Para un sitio de grabación nuevo sin validación local, el autor recomienda el teacher `v1`, que retiene mucho más rendimiento (0,544 frente a 0,313).
- Riesgo de falsos positivos y negativos por umbral: sin aplicar `thresholds.json` calibrado, el macro-F1 de test cae a 0,121. Los umbrales están calibrados sobre un conjunto concreto y pueden no transferirse a otras geografías o temporadas.
- Cobertura sesgada hacia las especies y condiciones presentes en InsectSet459 e iNat-Sounds-2024; especies raras o ausentes del entrenamiento no se detectarán de forma fiable.
- Etiquetas únicamente en inglés; no hay soporte multilingüe ni normalización taxonómica documentada.
- Entrada fija de 10 segundos a 16 kHz: no procesa audio de duración arbitraria sin troceado previo, lo que puede cortar cantos que cruzan ventanas.
- Licencia CC-BY-4.0 en los pesos: permite uso comercial con atribución; el código es Apache-2.0. Verificar la atribución requerida antes de redistribuir.
- La demo alojada y la API se retiraron el 2026-09-27; el despliegue corre por cuenta del usuario.
- No se han documentado análisis de sesgo por región geográfica ni auditorías de robustez frente a ruido antropogénico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stratus-labs/nocturne-v1-mini
- Teacher: https://huggingface.co/stratus-labs/nocturne-v1-teacher
- Dataset InsectSet459: no disponible (referenciado en la model card sin URL)
- Dataset iNat-Sounds-2024: no disponible (referenciado en la model card sin URL)
- Página de investigación: no disponible (el texto de la model card está truncado)
- Paper, blog, repositorio y demo: no disponibles en la información proporcionada
