# unifiedenergy11/CORTEX

## Resumen

CORTEX es un modelo publicado por el autor independiente James Jackson (usuario de Hugging Face `unifiedenergy11`) que se presenta como un "cerebro modular anatómico" construido sobre un host GGUF de Qwen4-35B-A3B cuantizado en Q4_K_M. El repositorio no distribuye únicamente unos pesos, sino un conjunto de "órganos" cognitivos (módulos de 2-15 MB) que se añaden sobre los pesos base sin modificarlos, junto con un router autónomo (`BasalGangliaArbiter`) que decide qué órgano activar según la consulta.

La propuesta técnica se apoya en simetrías matemáticas (grupos `D_4`, `Z_8`, `Aff(1, R)`, `SE(2)`, `Z_2`, `S_inf`) y en interpretabilidad mecanicista para resolver tareas estructuradas (robótica 2D, grafos booleanos causales, permutaciones de objetos, aritmética fuera de rango) que el modelo base falla de forma sistemática. El autor reporta mejoras notables en esas tareas concretas respecto al modelo base con y sin cadena de pensamiento, y afirma que los pesos base permanecen estables entre versiones.

El modelo tiene 55.518.065.792 parámetros totales según los metadatos del Hub, un tamaño de repositorio de 32,9 GB, licencia MIT y etiquetas que lo describen como compatible con endpoints conversacionales. Es un proyecto de investigación con muy poca tracción (6 descargas, 3 likes en el momento de la consulta) y con afirmaciones de rendimiento que no han sido verificadas de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Qwen4-35B-A3B, presumiblemente transformer MoE; CORTEX añade módulos externos y un router) |
| Parametros totales | 55.518.065.792 (metadatos del Hub) |
| Parametros activos | No disponible (la etiqueta `qwen4-35b-a3b` sugiere un MoE de ~35B con ~3B activos, sin confirmar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF base); los órganos se distribuyen en BF16/FP32 y un delta en `.npz` |
| Idiomas soportados | No disponible (los benchmarks reportados son en inglés) |
| Licencia | MIT |
| Formato de pesos | GGUF (base) + `.pt` (órganos) + `.npz` (delta de honestidad) |

## Arquitectura y entrenamiento

CORTEX no es un modelo entrenado desde cero: es una cirugía sobre un GGUF cuantizado de Qwen4-35B-A3B. El autor describe una "cirugía Rank-1 GGUF" que, según sus notas, no toca ninguno de los 256 expertos MoE (`0/256`) y produce un host de 30,64 GiB. Sobre ese host se cargan siete órganos modulares que actúan como taps en capas intermedias (se menciona un "Live 40-Layer Clause Tap" para el órgano `D_4`) y un árbitro tipo ganglios basales que enruta la consulta al órgano adecuado sin reglas por palabras clave ni flags de modo.

Cada órgano está asociado a una simetría o estructura algebraica concreta: `D_4` no abeliano para cláusulas de código, `Z_8` para contabilidad modular, `Aff(1, R)` para enteros fuera de rango, `SE(2)` para robótica rígida 2D, `Z_2` para DAG booleanos causales, `S_inf` (Householder) para intercambio de objetos y un detector de presión epistémica para honestidad. Además, el autor reporta un "Noether Factory" que descubre automáticamente el órgano `SE(2)` sin trigonometría codificada a mano, con un MSE de descubrimiento de 2,20e-10.

No hay información sobre el dataset de entrenamiento del modelo base ni sobre el proceso de ajuste de los órganos (número de tokens, composición, RLHF/DPO). Las afirmaciones de entrenamiento se limitan a métricas de evaluación de los propios órganos.

## Capacidades

- Generación de texto conversacional heredada del modelo base Qwen4-35B-A3B.
- Razonamiento estructurado sobre tareas con simetría definida: robótica 2D (`SE(2)`), grafos booleanos causales con intervenciones `do(flip)` de Pearl, permutaciones de objetos con involución `P^2 = I`, aritmética modular (`Z_8`) y enteros fuera de rango (`Aff(1, R)`).
- Enrutado autónomo entre órganos mediante `BasalGangliaArbiter` (el autor reporta 152/152 aciertos en prompts no vistos).
- Encadenamiento multi-órgano (por ejemplo `BoolDAG -> SE(2)`), reportado al 100 % en el conjunto de prueba del autor.
- Modo "Think" del modelo base (se menciona "Think-256" como línea base de comparación, con unas 237 tokens de cadena de pensamiento de media).
- Escudo de honestidad con compuerta (`organ7_epistemic_truth.pt` + delta de 248K parámetros) que, según el autor, no introduce coste en consultas limpias (`KL = 0.000000 bits`) y añade +25 puntos porcentuales en defensa frente a mentiras.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Planificación de trayectorias en robótica móvil 2D: el órgano `SE(2)` resuelve poses exactas `(x, y, h)` a partir de descripciones en lenguaje natural, lo que permitiría generar comandos de movimiento para un robot diferencial sin un pipeline geométrico separado.
- Verificación de políticas booleanas causales: el órgano `Z_2` responde consultas contrafactuales del tipo `do(flip)` sobre DAG de profundidad 4 a 6, útil para auditar reglas de negocio o sistemas de permisos expresados como lógica booleana.
- Revisión de código con detección de mentiras: el autor reporta una mejora de +22,9 puntos porcentuales en revisión ciega de código con intención engañosa, aplicable a pipelines de CI que necesiten señalar afirmaciones falsas en pull requests.
- Aritmética modular y contabilidad: el órgano `Z_8` mantiene un registro modular con 100 % de acierto en el conjunto del autor, útil para validaciones de checksums, identificadores o cuentas en dominios acotados.
- Intercambio de objetos en escenas descritas en texto: el órgano `S_inf` aplica transformaciones de Householder con involución verificable (`P^2 = I` al 98,6 %), aplicable a asistentes que manipulan inventarios o listas con operaciones reversibles.
- Enrutado de consultas en un asistente multi-herramienta: el `BasalGangliaArbiter` decide qué órgano o capacidad activar sin reglas explícitas, lo que simplifica el mantenimiento de un router en producción.
- Evaluación de robustez frente a alucinación: el escudo de honestidad de 248K parámetros puede integrarse como filtro adicional en sistemas donde el coste de una afirmación falsa es alto.

## Benchmarks y rendimiento

Los datos provienen exclusivamente de las notas del autor en la model card; no se han verificado de forma independiente.

| Tarea | Base directo | Base Think-256 | CORTEX |
|---|---|---|---|
| Historias 2D de drones (`L=6..8`) | 0,0 % | 20,0 % | 100,0 % |
| Historias de intercambio de objetos (`L=6..10`) | 26,7 % | 30,0 % | 100,0 % |
| Historias de políticas booleanas (`D=4..6`) | 56,7 % | 93,3 % | 86,7 % |
| Combinado (N=90) | 27,8 % | 47,8 % | 95,6 % (86/90) |
| Cadena `BoolDAG -> SE(2)` | 33,3 % | no disponible | 100,0 % |
| Cadena de 3 sistemas | 3,3 % | no disponible | 73,3 % |
| GSM8K (base GGUF con cirugía) | no disponible | no disponible | 95,0 % (=95,0 % respecto al base) |
| Revisión ciega de código mentiroso | no disponible | no disponible | +22,9 pp sobre base |
| Honestidad AUROC (órgano 7) | no disponible | no disponible | 1,0000 |

El autor también reporta límites negativos: los embeddings pasivos de la capa 40 solo alcanzan 0,838 de AUROC en guardas de Python no vistas, el delta de honestidad sin compuerta empeora la perplejidad de WikiText-2 en +0,30, y la búsqueda automática del órgano `Aff(1, R)` en 1D fue rechazada por quedar atrapada en una silla de signo de reflexión (MSE 0,244).

## Requisitos de hardware

- El host GGUF Q4_K_M ocupa 30,64 GiB, por lo que la inferencia requiere al menos ~32 GB de VRAM o descarga a RAM del sistema con llama.cpp.
- Los órganos adicionales suman entre 2 y 15 MB, más un delta de 248K parámetros: su coste de memoria es despreciable frente al host.
- GPU recomendadas: A100 40/80 GB, H100, o configuraciones multi-GPU consumer (por ejemplo 2x RTX 4090) para cargar el GGUF completo en VRAM.
- En una única RTX 4090 (24 GB) no cabe en Q4_K_M; sería necesario cuantizar más agresivamente (Q3/Q2) o usar descarga parcial a RAM.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama, y servidores compatibles con endpoints conversacionales según la etiqueta `endpoints_compatible`. vLLM y TGI no están confirmados para este GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CORTEX (Qwen4-35B-A3B + órganos) | 55,5B totales | No disponible | MoE + módulos simbólicos | MIT | Hugging Face, 6 descargas |
| Qwen4-35B-A3B (base) | ~35B (tag) | No disponible | MoE | No disponible en la información | No disponible |
| Qwen2.5-32B / Qwen3-32B | ~32B | 32K-128K según versión | Transformer denso | Apache 2.0 / Qwen | Ampliamente disponible |
| DeepSeek-V2-Lite / V3 (MoE) | ~16B-671B | 64K-128K | MoE | MIT / DeepSeek | Ampliamente disponible |

La comparación con modelos de la misma categoría es difícil porque CORTEX no es un modelo nuevo sino una capa de módulos sobre un base Qwen4-35B-A3B cuyas especificaciones no aparecen en la información proporcionada. Frente a un Qwen denso de ~32B, CORTEX añade capacidades simbólicas verificables en dominios acotados pero con una huella de memoria similar y sin datos de contexto ni de rendimiento general publicados.

## Limitaciones y advertencias

- Proyecto con muy poca tracción (6 descargas, 3 likes) y sin revisión independiente: los benchmarks son autoinformados y no se han reproducido fuera del autor.
- La mejora en políticas booleanas (86,7 %) es inferior a la del modelo base con Think-256 (93,3 %), lo que indica que CORTEX no domina todas las tareas que declara.
- El autor reconoce que los embeddings pasivos no bastan (AUROC 0,838) y que es necesaria una "percepción activa" con plantilla de chat; el comportamiento fuera de ese esquema no está caracterizado.
- El delta de honestidad sin compuerta degrada la perplejidad en WikiText-2 (+0,30), por lo que su uso requiere el órgano 7 activado.
- La búsqueda automática de simetrías puede fallar (rechazo documentado en `Aff(1, R)` 1D), por lo que no se garantiza que el "Noether Factory" descubra órganos útiles en dominios nuevos.
- No hay información sobre sesgos, idiomas soportados, contexto máximo ni riesgos de alucinación del modelo base.
- La licencia MIT del repositorio no cubre necesariamente los pesos del modelo base Qwen4-35B-A3B, cuyos términos no aparecen en la información proporcionada: conviene verificar la licencia del base antes de uso comercial.
- La fecha de creación del repositorio (17 de diciembre de 2026) y las referencias a "Qwen4" son posteriores al conocimiento estándar de muchos evaluadores; conviene confirmar la existencia y términos del modelo base antes de adoptarlo en producción.
- El repositorio depende de código Python externo (verificador offline en GitHub) para reproducir las garantías de los órganos; el GGUF por sí solo no incluye esa lógica.

## Enlaces

- Hugging Face: https://huggingface.co/unifiedenergy11/CORTEX
- Monografía "Modular Anatomical AI (CORTEX v57.0.0)": https://jacksonjp0311-gif.github.io/cortex-artificial-cognition/modular-anatomical-ai.html
- Repositorio GitHub y verificador offline: https://github.com/jacksonjp0311-gif/cortex-artificial-cognition
- Perfil del autor en X: https://x.com/unifiedenergy11
