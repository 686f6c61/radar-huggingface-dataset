# thucdangvan020999/aurora-wake-model

## Resumen

Aurora-wake es un modelo de detección de palabra de activación (wake-word) en streaming, desarrollado por el usuario de Hugging Face thucdangvan020999. Resuelve el problema clásico de los asistentes por voz siempre activos: detectar una frase concreta con baja latencia, bajo consumo computacional y una tasa de falsos positivos controlada. La "frase" es el alias `aurora`, aunque el autor indica que el audio real es la frase que se usa en producción.

La arquitectura es una cascada de dos etapas sobre BC-ResNet causal: una puerta pequeña siempre activa (53k parámetros, 14,4 MMAC/s) que abre un verificador mayor (189k parámetros) solo cuando la primera etapa supera un umbral. El modelo opera sobre log-mel de 40 y 80 bandas a 16 kHz, con buffers en anillo de 147 frames y decisión cada 50 ms. Se distribuye en TFLite (T10/T30) y ONNX (T1), con un tamaño total de 1,1 MB.

Es relevante por su enfoque de ingeniería orientado a producción embebida: cuantización agresiva, evaluación honesta frente a variantes sobreajustadas al banco de pruebas, y métricas explícitas de falsos positivos en inglés, vietnamita y entorno de coche. El autor publica además una release marcada como "test-fit" que advierte de que sus números son optimistas, lo cual es una práctica poco habitual y valiosa para evaluar el modelo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Cascada de dos etapas BC-ResNet causal (Stage 1: s1bc3; Stage 2: ver6e, BC-ResNet-6 causal) |
| Parámetros totales | 53k (etapa 1) + 189k (etapa 2) = 242k aproximados |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | Buffer de 147 frames de log-mel 80 (ventana de streaming, no contexto de texto) |
| Tipos de cuantización | TFLite T10/T30 y ONNX T1 (según nombres de release) |
| Idiomas soportados | Inglés y vietnamita (evaluado en ambos); no se declara cobertura formal |
| Licencia | other (no especificada en detalle) |
| Formato de pesos | TFLite y ONNX; checkpoints en PyTorch (`best.pt`) |

## Arquitectura y entrenamiento

El sistema es una cascada causal de dos etapas. La etapa 1 (`s1bc3`) es una red BC-ResNet pequeña, siempre activa, que consume log-mel de 40 bandas y consume 14,4 MMAC/s. Cuando su salida supera 0,7, abre una puerta durante 0,6 s. La etapa 2 (`ver6e`) es una BC-ResNet-6 causal de 189k parámetros que, al abrirse la puerta, resetea sus cachés y procesa los 147 frames del buffer en anillo de log-mel de 80 bandas; a partir de ahí, cada 50 ms calcula `p = softmax(media de los logits de los últimos 147 frames)[1]` y dispara el wake si `p` supera el umbral, con un refractario de 2 s.

El entrenamiento incluye destilación entre características (cross-feature distillation) desde un profesor `ver8_nc`, aumento de datos con RIRs y cortes minados, generación TTS y un filtro ASR. El autor publica los YAML de entrenamiento, los checkpoints y los scripts de evaluación de streaming, scoring y exportación. Los umbrales se eligieron únicamente sobre el conjunto de desarrollo, lo que refuerza la validez de los resultados de la release recomendada.

## Capacidades

- Detección de palabra de activación en streaming continuo a 16 kHz con latencia de decisión de 50 ms.
- Puerta siempre activa de bajo coste (14,4 MMAC/s) que reduce el cómputo del verificador.
- Verificación causal con buffer de 147 frames y recarga de caché al abrir la puerta.
- Funcionamiento en inglés y vietnamita, con evaluación específica de falsos positivos en ambos idiomas.
- Robustez evaluada en condiciones limpias, lejanas, de coche y con ruido de fondo (babble).
- Detección sobre audio TTS de estilo vietnamita (92,0% en la release recomendada).
- Exportación a TFLite (T10/T30) y ONNX (T1) para despliegue en dispositivos y servidores.
- No soporta tool calling, agentes ni generación de texto: es un clasificador de audio, no un LLM.

## Casos de uso

- Asistentes por voz en dispositivos embebidos: la etapa 1 siempre activa a 14,4 MMAC/s permite mantener la escucha permanente en microcontroladores o SoCs de baja potencia sin agotar la batería, abriendo la etapa 2 solo ante candidatos.
- Activación por voz en electrodomésticos y wearables: el tamaño de 1,1 MB y la exportación TFLite permiten integrar el modelo en firmware con memoria flash limitada.
- Detección en vehículo: el modelo se ha evaluado sobre 188,6 h de audio en coche con solo 2 falsos positivos en la release recomendada, lo que lo hace adecuado para activación manos libres en cabina.
- Aplicaciones multilingües inglés-vietnamita: útil para productos dirigidos a ambos mercados, con métricas separadas de falsos positivos por idioma.
- Filtrado previo en pipelines de ASR: usar la detección como disparador para activar un reconocedor de voz solo cuando se pronuncia la frase, reduciendo coste y consumo del ASR.
- Evaluación y ajuste de umbrales en producción: el pipeline.json y los scripts de evaluación publicados permiten recalibrar el umbral (0,88 en la release recomendada) según la tolerancia a falsos positivos del despliegue.
- Investigación en keyword spotting: los checkpoints, configuraciones y scripts de destilación entre características sirven como base reproducible para experimentos de KWS causal.

## Benchmarks y rendimiento

Resultados de la release recomendada `ver6e` @0,88 frente a las líneas base 3.8.7 y 3.8.6:

| Métrica | ver6e @0,88 | ver6h @0,88 (test-fit) | baseline 3.8.7 | baseline 3.8.6 |
|---|---|---|---|---|
| Fallos bench514 / 500 | 12 | 0 (optimista) | 5 | 4 |
| Falsos positivos bench514 / 23,9 h | 0 | 0 | 0 | 0 |
| Fallos dev limpio / lejano / coche (/2.906) | 47 / 311 / 359 | 56 / 364 / 380 | 356 / 797 / 1007 | 309 / 670 / 852 |
| FA inglés (46,4 h) / vietnamita (465 h) / coche (188,6 h) | 6 / 10 / 2 | 5 / 11 / 1 | 0 / 13 / 3 | 0 / 20 / 7 |
| FA vietnamita sellado (126,4 h, una pasada) | 1 | 1 | 2 | 4 |
| Detección TTS estilo vietnamita | 92,0% | 91,4% | 33,2% | 38,5% |

Cómputo y latencia:

| Métrica | Ours (ver6e) | Baseline |
|---|---|---|
| Cómputo siempre activo | 14,4 MMAC/s | 31,6 MMAC/s |
| Llamada mayor (x86, 1 hilo) | 0,81 ms | 2,2–3,0 ms |
| Tamaño | 1,1 MB | 2,66 MB |
| Retardo p50 | −245 ms | ~−150 ms |

El autor reconoce dónde pierde: en bench514 (12 fallos frente a 4–5), en babble a 10 dB y por debajo, y en falsos positivos en inglés (6 frente a 0).

## Requisitos de hardware

- VRAM: no aplica; es un modelo de audio de 1,1 MB que se ejecuta en CPU o aceleradores embebidos.
- GPU recomendadas: no necesarias; puede ejecutarse en CPU x86 con una sola hebra (0,81 ms por llamada mayor).
- Cabe en cualquier GPU consumer (RTX 4090, etc.) y en microcontroladores con memoria suficiente para el runtime TFLite.
- Opciones de despliegue: TFLite (T10/T30) para dispositivos, ONNX (T1) para servidores y edge, con implementación de referencia y demo web en vivo en el repositorio.
- Latencia: 0,81 ms por llamada mayor en x86 a 1 hilo; decisión cada 50 ms; retardo p50 de −245 ms.
- Throughput: no disponible de forma explícita; el coste siempre activo es de 14,4 MMAC/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Cómputo siempre activo | Tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aurora-wake (ver6e) | ~242k (53k + 189k) | 14,4 MMAC/s | 1,1 MB | other | Hugging Face |
| baseline 3.8.7 (referencia del autor) | no disponible | 31,6 MMAC/s | 2,66 MB | no disponible | no disponible |
| baseline 3.8.6 (referencia del autor) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos de wake-word comparables (Porcupine, Snowboy, etc.) en la información proporcionada; la comparativa se limita a las líneas base internas del autor.

## Limitaciones y advertencias

- Mayor tasa de fallos en bench514 que las líneas base (12 frente a 4–5), lo que indica menor recall en ese conjunto.
- Peor comportamiento en ruido babble a 10 dB y por debajo.
- Más falsos positivos en inglés que las líneas base (6 frente a 0 en 46,4 h).
- La release `ver6h` está marcada como test-fit: sus números son optimistas y no deben usarse para evaluar rendimiento real.
- Licencia "other" sin texto detallado: es necesario revisar las condiciones antes de uso comercial.
- Cobertura lingüística limitada a inglés y vietnamita; no se declara soporte formal de otros idiomas.
- El modelo es un clasificador binario de activación, no un modelo generativo: no razona, no genera texto y no soporta tool calling.
- Dependencia de la frase concreta y del umbral calibrado (0,88); cambios de frase o de dominio requieren reentrenamiento o recalibración.

## Enlaces

- Hugging Face: https://huggingface.co/thucdangvan020999/aurora-wake-model
- Dataset público: `aurora-wake-data` (TTS, cortes minados, RIRs, manifiestos)
- Benchmarks: `aurora-wake-bench` (privado)
- No se han encontrado papers, blogs, repositorios ni demos externos en la información disponible.
