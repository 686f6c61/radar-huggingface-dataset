# TheBoringDept/privacy-engine-pro

## Resumen

`privacy-engine-pro` es un modelo de detección de información personal identificable (PII) desarrollado por TheBoringDept, publicado en Hugging Face bajo licencia MIT. Se trata de un encoder ModernBERT de 32,1 millones de parámetros, afinado específicamente para etiquetado de secuencias con esquema BIO de 71 etiquetas, que identifica y permite redactar entidades sensibles en texto en inglés. Su objetivo es ofrecer máxima exhaustividad (recall) en la detección de PII con una tasa de falsos positivos muy baja, en un formato optimizado para CPU.

El modelo se distribuye exclusivamente en formato ONNX con cuantización INT8 dinámica selectiva, sin dependencia de PyTorch en tiempo de inferencia. El paquete completo ocupa unos 106 MB (`detector.onnx` de 102,18 MB más `tokenizer.json` de 3,58 MB), con un pico de memoria RSS de 372,6 MB en Python y 303,7 MB mediante CLI en Rust. En un solo hilo de CPU procesa documentos en torno a 25-27 ms (percentil 50 en el panel A), lo que lo hace viable para despliegues en servidores sin GPU o en entornos de borde.

Es relevante ahora porque combina un backbone ModernBERT compacto con entrenamiento consciente de cuantización (QAT), logrando métricas de detección de PII competitivas (macro span F1 de 0,9668 en Python) con un coste de infraestructura mínimo, algo crítico para pipelines de redacción de datos antes de enviarlos a modelos de lenguaje o almacenarlos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), backbone `jhu-clsp/ettin-encoder-32m` |
| Parámetros totales | 32.058.311 (32,1 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | INT8 dinámica selectiva (`dynamic_selective`), QAT con STE |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | ONNX (`detector.onnx`), tokenizer en `tokenizer.json` |
| Tamaño del repositorio | 0,1 GB (~106 MB de artefactos) |
| Esquema de etiquetas | BIO con 71 etiquetas |
| Librería | `onnx` |

## Arquitectura y entrenamiento

El modelo parte del encoder `jhu-clsp/ettin-encoder-32m` (MIT) y se ajusta de forma continua para etiquetado de secuencias BIO con 71 etiquetas orientadas a PII. El entrenamiento combina un warm-start desde `base-ettin-32m-fp32` (1 época, con `--freeze-layers 4`, precisión `bf16`, `outside_weight=0.87`, `critical_boost=1.25` y `org_boost=1.35`) con una época adicional de QAT ligera mediante STE (*straight-through estimator*) sobre 4.500 documentos y `act_clip=12.0`.

El conjunto de datos de entrenamiento consta de 15.100 documentos de entrenamiento, 1.150 de desarrollo y 1.150 de calibración, compuestos por corpus permisivos multidominio de PII, 2.500 textos reales sin PII cribados, 1.200 negativos operativos difíciles y 1.200 negativos sintéticos limpios. Se excluyeron los resúmenes de los paneles A-H y se aplicó MinHash LSH con umbral 0,75 (91 descartes) para evitar fuga de datos. La paridad PyTorch frente a ONNX FP32 presenta una diferencia máxima de 3,6e-5, y la puerta de calibración INT8 (`temperature=0.85`, `threshold=0.35`) supera los umbrales exigidos: el span F1 pasa de 0,9403 en FP32 a 0,9544 en INT8 (+1,41 puntos).

## Capacidades

- Detección de entidades PII en inglés mediante etiquetado BIO de 71 etiquetas (nombres, correos, organizaciones, identificadores y otras categorías sensibles).
- Redacción de texto: la API `PrivacyEngine.protect(...)` devuelve un resultado con `require()` para aplicar la redacción.
- Inferencia pura en CPU sin PyTorch, con runtime ONNX y CLI en Rust.
- Modo de alta exhaustividad orientado a recall crítico (macro critical recall de 0,9939 en Python).
- Control de falsos positivos en texto limpio (tasa de caracteres FP de 0,0006 en el panel H).
- No soporta tool calling, agentes, visión ni audio.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Redacción previa a LLM: ejecutar el detector sobre prompts y documentos antes de enviarlos a un modelo de lenguaje, sustituyendo o enmascarando PII para cumplir políticas de privacidad internas. Su coste en CPU (≈25 ms por documento a un hilo) permite interponerlo como paso síncrono en la pasarela de inferencia.
- Cumplimiento de RGPD en registros: procesar lotes de logs de soporte o tickets para localizar y redactar correos, nombres y organizaciones antes de archivarlos o compartirlos con terceros, aprovechando el bajo pico de memoria (≈300 MB en Rust).
- Anonimización de datasets de entrenamiento: filtrar corpus antes de publicarlos o usarlos en ajuste fino, con el esquema BIO de 71 etiquetas para distinguir categorías de PII y aplicar políticas de redacción diferenciadas.
- Redacción en el borde sin GPU: desplegar el CLI en Rust en servidores modestos o dispositivos con CPU, donde el modelo procesa aproximadamente 108 documentos por segundo en 4 núcleos, sin necesidad de aceleradores.
- Enmascarado en formularios y correos salientes: integrar la detección en flujos de envío de correo o generación de documentos para bloquear o redactar datos sensibles antes de la salida, apoyándose en el recall crítico alto (0,9939).
- Auditoría de falsos positivos en pipelines existentes: usar el panel H (0,967 de precisión con tasa de FP de 0,0006) como referencia para validar que la redacción no destruye texto legítimo en corpus operativos.
- Preprocesado para analítica: detectar y tokenizar PII en textos antes de alimentar motores de búsqueda o almacenes analíticos, manteniendo trazabilidad mediante los hashes SHA-256 publicados de los artefactos.

## Benchmarks y rendimiento

Resultados en el conjunto de evaluación retenido de 8 paneles (2.585 documentos en inglés):

| Runtime | A (p50) | B | D | E | F | C Cln | G Cln (FP) | H Cln (FP) | mSpan | mCrit | mCln |
|---|---:|---:|---:|---:|---:|---:|---|---|---:|---:|---:|
| Python (1 hilo) | 0,970 (27,5 ms) | 0,911 | 0,967 | 0,989 | 0,998 | 0,995 | 0,768 (0,0125) | 0,967 (0,0006) | 0,9668 | 0,9939 | 0,9100 |
| Rust CLI (1 hilo) | 0,977 (24,64 ms) | 0,906 | 0,967 | 0,989 | 0,998 | 0,995 | 0,768 | 0,967 | 0,9673 | 0,9918 | 0,9100 |

Mejoras respecto a la versión `v1`: macro PII de 0,9647 a 0,9668 (Python) y 0,9673 (Rust); recall crítico macro de 0,9888 a 0,9939; panel B de 0,901 a 0,911; panel F de 0,993 a 0,998; panel C de 0,985 a 0,995; panel G de 0,558 a 0,768 (+21,0 puntos); panel H de 0,903 a 0,967.

Calibración INT8 frente a FP32: FP32 span 0,9403, crit 0,9798, clean 0,9894, F1 0,9416; INT8 `dynamic_selective` span 0,9544 (+1,41), crit 0,9854 (+0,56), clean 0,9814, F1 0,9405.

Rendimiento: 27,5 ms p50 en Python y 24,64 ms en Rust CLI a un hilo; 108,3 documentos por segundo en 4 núcleos (Rust CLI).

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para inferencia en CPU.
- Memoria RAM: pico RSS de 372,6 MB en Python y 303,7 MB en Rust CLI.
- GPU recomendadas: no requeridas; el formato ONNX puede ejecutarse en CPU sin acelerador.
- Cabe en cualquier equipo de consumo: el paquete de artefactos ocupa unos 106 MB y el pico de memoria es inferior a 400 MB.
- Opciones de despliegue: runtime ONNX (Python con `privacy_engine`), CLI en Rust, y cualquier motor compatible con ONNX Runtime en CPU.
- Latencia y throughput: 27,5 ms p50 (Python, 1 hilo) y 24,64 ms (Rust CLI, 1 hilo) en el panel A; 108,3 documentos por segundo en 4 núcleos con Rust CLI.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas frente a modelos de terceros. La única referencia interna es la versión anterior `v1` del mismo proyecto, con las mejoras de métricas indicadas en la sección de benchmarks. El modelo declara ser aproximadamente 2 veces más lento que `privacy-engine-base` (`model="base"`), pero con mayor precisión y menor tasa de falsos positivos.

## Limitaciones y advertencias

- Solo inglés y solo texto; no cubre otros idiomas ni modalidades (imagen, audio).
- Aproximadamente 2 veces más lento que `privacy-engine-base`, por lo que en escenarios de altísimo throughput puede ser preferible la variante base.
- No es una certificación regulatoria, ni una garantía universal de seguridad, ni ofrece garantías de privacidad diferencial.
- El panel G (0,768 de precisión en texto limpio, con tasa de FP de 0,0125) muestra un rendimiento inferior al resto de paneles, lo que implica mayor riesgo de falsos positivos en ese tipo de contenido.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de errores de clasificación (falsos positivos y negativos) en entidades ambiguas o dominios no representados en el entrenamiento.
- Licencia MIT para el modelo; el backbone `jhu-clsp/ettin-encoder-32m` también es MIT y el SDK y código de entrenamiento son Apache-2.0. Los corpus de entrenamiento son permisivos (sin conjuntos `CC BY-NC`/`ND`).
- Verificar la integridad de los artefactos mediante los hashes SHA-256 publicados (`model.json`, `detector.onnx`, `tokenizer.json`) antes de desplegar en producción.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia pública de adopción ni validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/TheBoringDept/privacy-engine-pro
- Backbone: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
