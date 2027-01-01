# tezcatl-iztli/Quetzal-Qwen4-35B-A3B-q4

## Resumen

Quetzal-Qwen4-35B-A3B-q4 es una cuantización a 4 bits de Qwen4-35B-A3B, un modelo MoE multimodal (image-text-to-text) desarrollado originalmente por Qwen. La publicación corre a cargo del usuario tezcatl-iztli, que ha convertido y empaquetado los pesos en un formato propietario para su motor de inferencia en CPU llamado Quetzal. El modelo resuelve la ejecución de un MoE de 35B parámetros totales en hardware de consumo sin GPU: el repositorio ocupa 43,6 GB en disco y el motor requiere unos 7 GB de RAM.

La relevancia de esta ficha radica en su especialización: no es una cuantización estándar (GGUF o similar), sino un formato cerrado (`nexllm`, `q4e`, `q4c`, `ngc`) que sólo carga el motor Quetzal. No es compatible con transformers ni con llama.cpp. El modelo base está publicado bajo Apache-2.0, pero esta versión modificada se distribuye bajo AGPL-3.0, con atribución al proyecto original y aviso de modificación.

Incluye cuantización mixta: expertos a 4 bits con 16 niveles no uniformes (Lloyd–Max), atención lineal con `q`/`v`/`z` a 5 bits y `k` a 4 bits, y capas densas, normas y embeddings a int8 agrupados de 64 en 64. La torre visual también está empaquetada, por lo que conserva capacidades image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con atención lineal (según cambios descritos en la model card: "atención lineal", 40 capas × 256 expertos) |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | no disponible (la model card no detalla el número activo; el sufijo A3B sugiere ~3B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: expertos a 4 bits (16 niveles Lloyd–Max); atención lineal q/v/z a 5 bits y k a 4 bits; atención restante, normas, MLP densa y embeddings a int8 en grupos de 64; `lm_head` en tabla de dos etapas |
| Idiomas soportados | es, en |
| Licencia | AGPL-3.0 (pesos modificados); Apache-2.0 para el modelo base original |
| Formato de pesos | Propietario del motor Quetzal: `.nexllm`, `.q4e`, `.q4c`, `.ngc`, `.ngv`, `.tabla` (no compatible con transformers ni llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un MoE multimodal (entrada imagen + texto, salida texto) con 40 capas y 256 expertos por capa, según los cambios de cuantización listados. Integra una torre visual (`visual_qwen4.ngv`, 893.599.744 bytes) y una atención lineal cuya peculiaridad en esta versión es la cuantización diferenciada por proyección (`q`, `v`, `z` a 5 bits; `k` a 4 bits). La model card no aporta datos sobre tokens de entrenamiento, composición del dataset ni etapas de RLHF/DPO del modelo base; esa información no está disponible en la fuente.

La modificación de tezcatl-iztli afecta exclusivamente a la representación de los pesos y al empaquetado para el motor Quetzal. Se incluyen dos "índices" (`qwen4_lloyd_qkvqv5_z5.ngc` como configuración por defecto y `qwen4_lloyd_lineal8.ngc` como modo de más calidad con toda la atención lineal a 8 bits, que el motor activa con `-Dinamico`). También se distribuye un archivo de calibración de "dudas" (`metacognicion.cal`, 266 bytes) y una tabla de n-gramas empaquetada (`ngramas.nexllm`, 21,7 GB). La model card documenta calidad medida frente a una copia int8 del mismo modelo sobre 2.196 tokens: KL de 0,0825 con una coincidencia de elección de token del 90,16% (0,0738 de KL en modo línea-dinámica, a 1,03× de tiempo).

## Capacidades

- Generación de texto multimodal: procesa imagen y texto (pipeline `image-text-to-text`), heredando la torre visual del modelo base.
- Razonamiento y conversación multilingüe en es y en.
- Ejecución íntegra en CPU x86-64 con AVX2 sin GPU, lo que permite desplegar un MoE de 35B en equipos de gama baja.
- Uso de tablas de n-gramas empaquetadas para acelerar la decodificación en el motor Quetzal.
- Modo de calidad alternativo (`-Dinamico`) con toda la atención lineal a 8 bits a cambio de ~3.000 MB extra de RAM y 1,03× de tiempo.
- No se documentan en la model card capacidades de tool calling, function calling, agentes o multi-step reasoning; se consideran no disponibles.

## Casos de uso

- Asistente multimodal en portátil de gama baja: con 7 GB de RAM y un Ryzen 3 7320U (4 núcleos) el modelo responde en 0,25–0,8 s/token; útil para prototipos internos de visión + texto sin presupuesto de GPU.
- Descripción y análisis de imágenes en servidores sin GPU: la torre visual empaquetada permite clasificar, resumir o etiquetar capturas y documentos con un pipeline `image-text-to-text` desplegado en un servidor modesto.
- Pruebas de concepto de MoE multimodal en CPU: permite evaluar el comportamiento de un 35B/3B activos en entornos aislados antes de escalar a una instalación con GPU.
- Investigación sobre cuantización agresiva: el repositorio incluye datos medidos (KL 0,0825, coincidencia 90,16% frente a int8) y archivos de calibración, lo que sirve como referencia para estudios de cuantización de MoE.
- Chat y resumen multilingüe es/en en entornos con regulaciones de software libre: la licencia AGPL-3.0 encaja en despliegues donde el código fuente ya se libera.
- Evaluación de latencia en CPU en distintos modos: el doble índice (`-Dinamico` y valor por defecto) permite comparar velocidad y calidad en el mismo equipo con un simple cambio de parámetro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas internas de cuantización (KL de 0,0825 y coincidencia de palabra de 90,16% frente a una copia int8 del mismo modelo, sobre 2.196 tokens; 0,0738 y 1,03× de tiempo en modo `-Dinamico`) y velocidad de 0,25–0,8 s/token en AMD Ryzen 3 7320U con 7,2 GB de RAM. No se midió contra el modelo original sin cuantizar ni con pruebas públicas.

## Requisitos de hardware

- CPU: x86-64 con AVX2 (obligatorio).
- RAM: unos 7 GB para el modo por defecto; el modo `-Dinamico` (atención lineal completa a 8 bits) parte de 3.000 MB adicionales para el motor.
- Disco: 44 GB para los pesos y archivos asociados.
- VRAM: no se requiere GPU; el motor Quetzal es CPU-only.
- GPU recomendadas: no aplica en esta versión; la model card no documenta soporte acelerado por GPU.
- Cabe en hardware de consumo: sí, en procesadores de portátil de gama baja con 7 GB de RAM (el ejemplo documentado es un AMD Ryzen 3 7320U con 7,2 GB).
- Opciones de despliegue: exclusivamente el motor Quetzal (github.com/tezcatl-iztli/quetzal). No es cargable en vLLM, llama.cpp, Ollama, TGI ni transformers.
- Latencia: 0,25–0,8 s/token en Ryzen 3 7320U (4 núcleos), variable según carga del sistema y tamaño de contexto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad / formato |
|---|---|---|---|---|
| Quetzal-Qwen4-35B-A3B-q4 (esta ficha) | 35B totales (MoE, ~3B activos por nomenclatura) | no disponible | AGPL-3.0 | Sólo motor Quetzal (CPU) |
| Qwen4-35B-A3B (base, original) | 35B totales (MoE) | no disponible | Apache-2.0 | Publicado por Qwen; formatos estándar |
| Cuantizaciones GGUF de modelos MoE similares | no disponible (no se identifica un comparable exacto en la búsqueda) | no disponible | depende del modelo base | llama.cpp / GGUF |

No se dispone de otros modelos directamente comparables en la información proporcionada (misma arquitectura MoE de 35B y cuantización a 4 bits para CPU). La diferencia clave frente al base es la licencia (AGPL-3.0 frente a Apache-2.0) y la portabilidad nula fuera del motor Quetzal.

## Limitaciones y advertencias

- Formato propietario: no es compatible con transformers, llama.cpp, vLLM, Ollama ni TGI; sólo carga con el motor Quetzal.
- Licencia AGPL-3.0 sobre los pesos modificados: cualquier uso en servicio de red obliga a liberar el código asociado; el uso comercial del código del motor exige la licencia comercial separada.
- Idiomas limitados a es y en (model card); puede degradar en otras lenguas.
- No hay benchmarks públicos ni comparación con el modelo sin cuantizar; la calidad se ha medido sólo contra una copia int8 del propio modelo en 2.196 tokens.
- La cuantización a 4 bits de los expertos y a 4–5 bits de la atención lineal introduce divergencia respecto al original (KL 0,0825 frente a int8; y previsiblemente mayor frente al full precision).
- Contextos largos degradan la latencia (0,25–0,8 s/token en el ejemplo y "más lento" con contextos largos).
- Riesgo de alucinación y sesgos del modelo base no documentados en la model card; no se han publicado evaluaciones.
- El repositorio tiene 0 descargas y 1 "like" en el momento de la consulta, por lo que el ecosistema de la comunidad es mínimo.
- La model card no detalla longitudes de contexto máximas ni número de parámetros activos; conviene verificar la ficha del modelo base Qwen/Qwen4-35B-A3B antes de producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tezcatl-iztli/Quetzal-Qwen4-35B-A3B-q4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Quetzal: https://github.com/tezcatl-iztli/quetzal
- Licencia del repositorio: https://huggingface.co/tezcatl-iztli/Quetzal-Qwen4-35B-A3B-q4/blob/main/LICENSE
- Licencia Apache-2.0 heredada: https://huggingface.co/tezcatl-iztli/Quetzal-Qwen4-35B-A3B-q4/blob/main/LICENSE-APACHE
- Aviso de modificación: https://huggingface.co/tezcatl-iztli/Quetzal-Qwen4-35B-A3B-q4/blob/main/NOTICE
