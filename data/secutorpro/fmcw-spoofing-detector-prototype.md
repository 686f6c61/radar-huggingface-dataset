# secutorpro/fmcw-spoofing-detector-prototype

## Resumen

El FMCW Spoofing Detector — Prototype es un modelo de clasificación binaria de señales radar FMCW (Frequency Modulated Continuous Wave) diseñado para detectar ecos falsos o usurpados (spoofing) en retornos radar. Lo desarrolla el usuario secutorpro y se presenta como una reconstrucción corregida del detector de jammers de Ajinkya-001, con un rediseño metodológico que evita fugas de etiqueta entre clases y realiza la partición del dataset por escena en lugar de por muestra.

El modelo es una red neuronal convolucional 1D implementada en PyTorch que procesa vectores de 512 muestras de la señal de batido FMCW tras el mezclado, muestreada a 10 MHz. El repositorio incluye además un portaje completo a Rust puro que reimplementa manualmente las capas Conv1d, MaxPool, AdaptiveAvgPool, Linear y sigmoid, sin dependencias de frameworks de machine learning, lo que permite inferencia embebida de baja latencia.

Su relevancia es doble: por un lado aborda un problema de guerra electrónica (detección de ecos fantasma en radares FMCW), y por otro demuestra una práctica de despliegue reproducible con verificación bit a bit entre PyTorch y Rust. No obstante, se trata de un prototipo con dataset sintético y sin licencia declarada, por lo que su uso en producción requiere validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN 1D (Conv1d, MaxPool, AdaptiveAvgPool, Linear, sigmoid) |
| Parametros totales | no disponible (pesos exportados de 91 652 bytes en f32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada fija de 512 muestras de señal) |
| Tipos de cuantizacion | no disponible (exportación en f32 little-endian) |
| Idiomas soportados | no disponible (modelo de señales, no de texto) |
| Licencia | no disponible |
| Formato de pesos | f32 plano (`export/weights.bin`) + `export/manifest.json`; pesos PyTorch no especificados |

## Arquitectura y entrenamiento

La arquitectura es una CNN 1D que opera sobre la señal de batido FMCW de 512 muestras a 10 MHz. La pipeline de capas incluye convoluciones 1D, max pooling, adaptive average pooling, una capa lineal y una activación sigmoid para producir una probabilidad de spoofing. El modelo se entrenó sobre 5000 señales sintéticas con relaciones señal-ruido (SNR) entre 10 y 30 dB.

La contribución metodológica principal es la corrección del diseño original: se eliminan los solapamientos de retardos y atenuaciones entre clases que provocaban fuga de etiqueta, y se realiza una partición 80/10/10 por escena, de modo que las escenas de test no aparecen en entrenamiento. No se especifican técnicas de aumento de datos, función de pérdida ni detalles del optimizador en la información disponible.

## Capacidades

- Clasificación binaria de retornos radar FMCW en dos clases: real y spoofed (eco fantasma).
- Procesamiento de vectores de 512 muestras de la señal de batido a 10 MHz.
- Inferencia en Python mediante PyTorch (clase `SpoofNet`).
- Inferencia en Rust puro sin dependencias de ML, con solo `serde`, `serde_json` y `ureq`.
- Verificación bit a bit entre implementaciones: desviación máxima de 4,79e-9 frente a PyTorch.
- Latencia de aproximadamente 2,2 ms por inferencia en 2 núcleos de CPU (build release, rustc 1.99.1).
- No dispone de tool calling, capacidades de agente, multilingüismo ni generación de texto.

## Casos de uso

- Detección de ecos fantasma en radares FMCW: el modelo clasifica cada retorno como real o spoofed, permitiendo descartar ecos inyectados por un atacante en sistemas de radar automotriz o de vigilancia.
- Despliegue embebido en sistemas de guerra electrónica: el portaje a Rust puro permite integrar la inferencia en dispositivos con recursos limitados sin arrastrar un runtime de PyTorch.
- Validación de cadenas de procesamiento radar: sirve como referencia para comprobar que la señal de batido capturada por el front-end coincide con la esperada y no ha sido manipulada.
- Monitorización de integridad en sensores automotrices: con 2,2 ms por inferencia en CPU, puede ejecutarse en tiempo real sobre flujos de radar de vehículos para detectar interferencias maliciosas.
- Investigación en seguridad de sistemas radar: el repositorio documenta una metodología corregida de partición por escena y evita fugas de etiqueta, útil como base para experimentos reproducibles.
- Prototipado rápido de clasificadores de señales: la separación entre pesos exportados, manifiesto y vectores de test facilita portar el modelo a otros lenguajes o plataformas.
- Formación y docencia: ejemplo didáctico de reimplementación manual de capas CNN y verificación numérica entre frameworks.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy (test, escenas no vistas) | 0,9680 |
| Matriz de confusion | [[250, 0], [16, 234]] |
| Muestras de test | 500 (250 reales, 250 spoofed) |
| SNR del dataset | 10–30 dB |
| Latencia de inferencia (Rust, 2 nucleos CPU) | ~2,2 ms |
| Desviacion maxima Rust vs PyTorch | 4,79e-9 (tolerancia 1e-4) |

La matriz de confusión indica 0 falsos positivos y 16 falsos negativos sobre 250 muestras spoofed, es decir, una tasa de detección del 93,6 % y una precisión del 100 % en la clase spoofed dentro del conjunto de test.

## Requisitos de hardware

- VRAM estimada: no aplica de forma significativa; los pesos ocupan 91 652 bytes en f32, por lo que cabe en cualquier GPU consumer e incluso en microcontroladores.
- GPU recomendadas: no necesarias; el modelo está pensado para CPU.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) e incluso en sistemas embebidos.
- Opciones de despliegue: PyTorch (Python) o binario Rust puro con `cargo run --release`.
- Latencia: ~2,2 ms por inferencia en 2 núcleos de CPU con build release.
- Throughput estimado: no disponible de forma explícita, pero coherente con cientos de inferencias por segundo en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| secutorpro/fmcw-spoofing-detector-prototype | CNN 1D | 512 muestras FMCW | 0,9680 | no disponible | Hugging Face |
| Ajinkya-001/An-AI-Based-FMCW-Radar-Jammer-Detector | CNN 1D (original) | señales FMCW | no disponible (con fuga de etiqueta) | no disponible | GitHub |

No se dispone de información sobre otros modelos comparables de detección de spoofing FMCW en la documentación proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con señales sintéticas (SNR 10–30 dB); el rendimiento en señales reales de radar no está validado.
- Dataset de 5000 muestras y test de 500; la significación estadística de la accuracy es limitada.
- 16 falsos negativos sobre 250 muestras spoofed: un 6,4 % de ecos falsos no detectados, crítico en aplicaciones de seguridad.
- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor.
- No se especifican sesgos ni composición demográfica (no aplica), pero el dominio de entrenamiento acota fuertemente la generalización.
- Dependencia de la parametrización concreta del radar (512 muestras a 10 MHz); cambios en la frecuencia de muestreo o en la forma de onda requieren reentrenamiento.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere ausencia de validación por la comunidad.
- El código Python de arquitectura no está incluido en el repositorio; se referencia un `model_stub` externo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/secutorpro/fmcw-spoofing-detector-prototype
- Carpeta Rust del repositorio: https://huggingface.co/secutorpro/fmcw-spoofing-detector-prototype/tree/main/rust
- Repositorio original de referencia: https://github.com/Ajinkya-001/An-AI-Based-FMCW-Radar-Jammer-Detector
- ML Intern: https://hf.co/chat?mode=ml-intern
