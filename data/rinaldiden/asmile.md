# rinaldiden/asmile

## Resumen

Asmile v1.2.8 es un sistema de asistencia a la conducción para bicicletas de tracción humana desarrollado por rinaldiden dentro del proyecto "Moving One Billion People". No es un modelo de lenguaje, sino un conjunto de redes neuronales de visión por computador empaquetadas en formato ONNX que realizan segmentación semántica (61 clases) y estimación de profundidad estéreo a partir de dos cámaras, con el objetivo de asistir al ciclista frenando y corrigiendo el manubrio.

El componente principal publicado es un modelo de segmentación semántica basado en DDRNet-23-slim con resolución de entrada de 512x288 en escala de grises, cuantizado a INT8 y con formato NHWC, orientado a ejecución en dispositivos de borde como Raspberry Pi. El repositorio incluye además un modelo estéreo ("piccolino") para calcular distancia a partir de dos cámaras, con una variante optimizada que reduce un 47% el cómputo manteniendo decisiones idénticas en 5656 comparaciones.

El sistema opera en niveles de autonomía: registra (L0), decide en sombra sin actuar (L1), comanda el freno (L2, en pruebas en carretera) y comanda el esterzo con correcciones de hasta 8 grados (L3, en pruebas). La autonomía completa (L4) no está implementada. Es relevante como ejemplo de despliegue de visión embebida en hardware de bajo coste con requisitos de latencia estrictos (111 ms medianos desde fotograma hasta decisión).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DDRNet-23-slim (segmentación semántica) y red estéreo "piccolino" (estimación de distancia); no disponible el detalle exacto de la red estéreo |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 512x288 en escala de grises para segmentación) |
| Tipos de cuantizacion | INT8 (segmentación); no disponible para el modelo estéreo |
| Idiomas soportados | it, en (etiquetas de la model card; el modelo procesa imágenes, no texto) |
| Licencia | other |
| Formato de pesos | ONNX (INT8, NHWC para segmentación) |

## Arquitectura y entrenamiento

La segmentación se realiza con DDRNet-23-slim, una arquitectura de segmentación semántica en tiempo real con ramas duales (resolución alta y baja) y fusión de características. El modelo principal tiene 61 clases, opera sobre imágenes en escala de grises de 512x288, está cuantizado a INT8 y usa disposición NHWC, lo que indica optimización para inferencia en dispositivos de borde. La model card menciona que fue "aprendida del maestro" (aprendizaje por destilación desde un modelo maestro), aunque no se detallan el número de tokens, la composición del dataset ni si hubo RLHF o DPO (no aplica a un modelo de visión).

El módulo estéreo "piccolino" calcula la distancia usando siempre las dos cámaras. La variante "veloce" (v1.2.7) mantiene la misma red y los mismos pesos que la v3d pero reduce un 47% el cómputo en Mac; en 5656 decisiones las salidas son idénticas. No se especifican detalles de entrenamiento, dataset ni innovaciones técnicas adicionales más allá de la cuantización y la optimización de cómputo.

## Capacidades

- Segmentación semántica de imágenes en 61 clases sobre entradas de 512x288 en escala de grises.
- Estimación de distancia mediante visión estéreo con dos cámaras.
- Detección de objetos y cálculo de corredor de circulación (mencionados como compartimentos del sistema).
- Generación de decisiones de frenado proporcional al peligro y correcciones de esterzo limitadas a 8 grados.
- Control en tiempo real con latencias medidas de 111 ms medianos (157 ms en el percentil 95, máximo 212 ms) desde fotograma hasta decisión.
- Ejecución en Raspberry Pi y Mac mediante ONNX.
- No dispone de generación de texto, razonamiento, código, tool calling ni capacidades de agentes; no es un modelo de lenguaje.

## Casos de uso

- Asistencia al frenado en bicicleta: el modelo de segmentación detecta obstáculos y el sistema comanda un freno hidráulico proporcional al peligro, con pre-carga a 24 grados cuando se aproxima un riesgo. Es adecuado por su latencia de 111 ms medianos y su ejecución en hardware embebido.
- Corrección de trayectoria en ciclismo urbano: el sistema calcula márgenes laterales (mínimo 0,20 + 0,03 × velocidad en metros) y aplica correcciones de hasta 8 grados de manubrio, con buzzer de aviso. Adecuado para asistencia en vías estrechas.
- Estimación de distancia a obstáculos con visión estéreo: el módulo "piccolino" usa dos cámaras para calcular profundidad, útil en sistemas de seguridad de bajo coste que no pueden emplear LiDAR.
- Prototipado de conducción autónoma de bajo coste: el proyecto sirve como plataforma de investigación para niveles L0-L3 en vehículos ligeros, con registro de datos y comparación entre decisiones del sistema y del conductor.
- Sistemas de accesibilidad para movilidad asistida: el proyecto se enmarca en "Moving One Billion People" y apunta a personas con dificultades de movilidad, con control de freno y esterzo asistido.
- Despliegue de visión embebida en Raspberry Pi: los modelos ONNX INT8 están optimizados para dispositivos de borde, adecuados para prototipos con restricciones de cómputo y energía.
- Investigación en cuantización y optimización de redes de segmentación: la comparación entre variantes (v3d frente a veloce, con 47% menos cómputo y decisiones idénticas) es un caso práctico de optimización sin pérdida de precisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye métricas operativas del sistema en carretera:

| Metrica | Valor |
|---|---|
| Latencia fotograma a decisión (mediana) | 111 ms |
| Latencia fotograma a decisión (percentil 95) | 157 ms |
| Latencia fotograma a decisión (máximo) | 212 ms |
| Cadena de borde (mediana / p95) | 84 ms / 110 ms |
| Frenadas solicitadas y ejecutadas (prueba en carretera) | 18 de 18 |
| Frenadas por encima de 35 grados | 6 |
| Correcciones de esterzo (giros del 16/12) | 44, ninguna en sentido incorrecto |
| Reducción de cómputo de la variante veloce | 47% en Mac |
| Decisiones idénticas entre variantes estéreo | 5656 de 5656 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 2.3 GB, pero incluye múltiples modelos y artefactos; el modelo de segmentación INT8 es de tamaño reducido.
- GPU recomendadas: no disponible. El proyecto está orientado a Raspberry Pi y Mac, no a GPU de datacenter.
- Cabe en hardware de consumo: sí, está diseñado para Raspberry Pi y se han medido latencias en Mac.
- Opciones de despliegue: ONNX Runtime (formato nativo de los pesos); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de visión.
- Latencia y throughput estimados: 111 ms medianos y 212 ms máximos desde fotograma hasta decisión en la bicicleta #001; cadena de borde de 84 ms medianos y 110 ms en el percentil 95.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de segmentación semántica o estéreo.

## Limitaciones y advertencias

- El sistema no conduce de forma autónoma: el ciclista permanece siempre en la bicicleta con las manos en el manubrio y la palanca de freno. El nivel L4 (autonomía completa) no está implementado.
- El esterzo está en pausa desde el 17/12 por el cambio de sensores; las correcciones de hasta 8 grados solo se han probado en carretera y las curvas amplias solo en modo sombra.
- La estimación de ángulo amplio (hasta 40 grados) en modo sombra se basa actualmente en la curva que el ciclista ya está realizando, no en la carretera vista por delante; el siguiente paso (D040) es calcularlo a partir de la carretera visible.
- La distancia se calcula siempre con dos cámaras; no hay modo monocular.
- Licencia "other": no se detallan los términos de uso comercial en la información disponible, por lo que debe consultarse el repositorio antes de un uso comercial.
- El modelo está entrenado para segmentación en escala de grises a 512x288; no se especifican condiciones de iluminación, clima o dominios fuera de los datos de entrenamiento.
- Riesgo de alucinación no aplica (no es un modelo generativo), pero sí existe riesgo de error de segmentación o de distancia en condiciones no cubiertas por el dataset de entrenamiento.
- Los idiomas it y en son etiquetas de la model card; el modelo no procesa texto, por lo que no hay soporte multilingüe en el sentido habitual.
- La model card está en italiano y el proyecto se encuentra en fase de pruebas en carretera; no hay evidencia de validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/rinaldiden/asmile
- Repositorio de evolución del proyecto (referenciado en la model card): `EVOLUZIONE.md` dentro del repositorio de Hugging Face.
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
