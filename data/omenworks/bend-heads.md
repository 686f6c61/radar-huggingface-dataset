# OmenWorks/bend-heads

## Resumen

`OmenWorks/bend-heads` no es un modelo de lenguaje con pesos publicados, sino un repositorio de soporte que describe una arquitectura de "cabezas" (heads) intercambiables sobre un modelo base cargado. La propuesta del autor es que un mismo modelo base, una vez cargado en memoria, pueda cambiar de "modo" (decisiones estructuradas de una familia concreta) sin necesidad de recargar pesos, simplemente sustituyendo la cabeza que actúa como interfaz. El repositorio se presenta explícitamente como un mapa de soporte ("no weights yet"), es decir, documentación de qué cabezas están integradas y con qué nivel de paridad numérica respecto a sus referencias.

Las cabezas descritas pertenecen a familias de terceros: `kev-native` (modo de decisión nativo del base `bend-4b`), `clef-flash` (familia Clef de Cloudflare), `jev-r2` (familia Jev de TypeSafe) y `clef-omni` (release omni de Cloudflare del 2026-10-09). El autor reporta verificaciones de paridad numérica (diferencias de probabilidad y ejecuciones byte-idénticas) como criterio de admisión, lo que sitúa el proyecto en una fase de validación de infraestructura más que de publicación de un modelo entrenado.

La relevancia actual del repositorio es limitada para quien busque un modelo listo para usar: no hay pesos, no hay pipeline declarado, no hay licencia especificada y no hay datos de entrenamiento ni benchmarks de capacidad. Su interés es fundamentalmente arquitectónico, como propuesta de diseño para motores de inferencia que multiplexan modos sobre una única copia del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio describe cabezas de interfaz sobre modelos base de la familia Qwen, sin detallar la arquitectura del base) |
| Parametros totales | no disponible (se menciona `bend-4b` como modelo base de una familia por tamano, sin cifra de parametros) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se menciona una ruta GPU con int8 y una ruta MLX, sin catalogo de cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio no contiene pesos) |

## Arquitectura y entrenamiento

El repositorio no documenta el entrenamiento de ningún modelo. Lo que describe es un esquema de composición: un modelo base de una familia por tamaño (`bend-4b`, y por extensión otros tamaños) se carga una sola vez y sobre él se montan cabezas entrenadas que convierten esa carga en un "modo" de decisión estructurada. La regla explícita del autor es que una cabeza en "forma cableada" (una interfaz entrenada sobre un base soportado, incluidos los bases de la familia Qwen) es la forma que el runtime ya carga, mientras que una arquitectura de cabeza genuinamente nueva requiere un port.

El material aporta métricas de verificación de implementación, no de calidad de modelo. Para `clef-flash` se reporta una paridad de |Δp| = 0.0092 frente a la referencia tras corregir un problema de conexión, una ruta GPU con int8 ≤0.013 y top-1 de 24/24, y en el caso Clef Flash 9B sobre RTX 3090 con SYS1-DUAL, 28/28 decisiones byte-idénticas sobre 24 goldens con chat en el mismo proceso, usando 6.491 MiB frente a 12.597 MiB con dos motores residentes. Para `jev-r2` se reportan 313/313 ejecuciones byte-precisas con |dp| máximo de 2.2e-6. Para `kev-native` se indica que 12 ejecuciones de una misma petición de decisión en el motor de teléfono/Mac fueron byte-idénticas, y se advierte de que una sesión que mezcle chat y decisiones aún no ha sido validada. `clef-omni` está en cola y no se ha ejecutado.

## Capacidades

- Cambio de modo sin recarga: la propuesta central es alternar entre cabezas de decisión sobre una única copia cargada del modelo base.
- Decisiones estructuradas: cada cabeza corresponde a una familia de decisiones concretas (`kev-native`, `clef-flash`, `jev-r2`, `clef-omni`).
- Chat y decisiones en el mismo proceso: documentado para `clef-flash` en la configuración SYS1-DUAL, con 28/28 decisiones byte-idénticas sobre 24 goldens.
- Ejecución en dos rutas de motor: se mencionan una ruta GPU con int8 y una ruta MLX.
- Reproducibilidad numérica como capacidad verificable: paridad |Δp| y ejecuciones byte-idénticas como criterio de admisión de cabezas.
- Generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling, agentes y multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Evaluación de arquitecturas de multiplexación de modos: el repositorio sirve para estudiar si un motor de inferencia puede servir varias familias de decisiones desde una sola carga, midiendo el ahorro de memoria reportado (6.491 MiB frente a 12.597 MiB con dos motores residentes en el caso Clef Flash 9B sobre RTX 3090).
- Verificación de paridad en ports de cabezas: los receipts de `jev-r2` (313/313 ejecuciones byte-precisas, |dp| máximo 2.2e-6) sirven como plantilla de criterio de aceptación para validar una implementación nueva frente a su referencia.
- Diseño de runtimes con presupuesto de VRAM ajustado: la comparación de memoria entre una copia con cabeza intercambiable y dos motores residentes es directamente aplicable a despliegues en una sola GPU consumer o de gama profesional.
- Integración de familias de terceros: el mapa indica qué cabezas están cableadas (`clef-flash`, `jev-r2`), cuál es nativa (`kev-native`) y cuál está pendiente (`clef-omni`), lo que permite planificar qué familia adoptar según el estado de soporte.
- Validación de sesiones mixtas chat y decisión: el propio autor señala que la sesión mixta de `kev-native` no está validada, lo que convierte este punto en un caso de prueba pendiente antes de llevar el esquema a producción.
- Referencia para documentación de soporte de motores: el formato de receipts etiquetados por modelo medido (`SUPPORT-MAP.md`) es reutilizable como plantilla de trazabilidad en proyectos de inferencia que integran múltiples cabezas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos numéricos del repositorio son métricas de paridad de implementación, recogidas en la tabla siguiente.

| Metrica | Cabeza / modelo medido | Valor |
|---|---|---|
| Paridad de probabilidad tras corrección de conexión | `clef-flash` | \|Δp\| 0.0092 frente a referencia |
| Paridad en ruta GPU int8 | `clef-flash` | ≤0.013; top-1 24/24 |
| Decisiones byte-idénticas (SYS1-DUAL, 24 goldens) | Clef Flash 9B · RTX 3090 | 28/28 |
| Memoria de tarjeta, una copia con cabeza | Clef Flash 9B · RTX 3090 | 6.491 MiB |
| Memoria de tarjeta, dos motores residentes | Clef Flash 9B · RTX 3090 | 12.597 MiB |
| Ejecuciones byte-precisas | `jev-r2` | 313/313; \|dp\| máximo 2.2e-6 |
| Repeticiones idénticas de una petición de decisión | `kev-native` (motor teléfono/Mac) | 12 ejecuciones byte-idénticas |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el modelo base; el único dato concreto es el consumo de 6.491 MiB en una RTX 3090 con Clef Flash 9B y una copia con cabeza intercambiable.
- GPU recomendadas: RTX 3090 es la única GPU mencionada explícitamente en las mediciones.
- Cabe en GPU consumer: sí, según el caso medido de Clef Flash 9B en RTX 3090 (6.491 MiB); no hay datos para otros tamaños de la familia `bend-*`.
- Opciones de despliegue: el repositorio menciona el "Bend engine" y una ruta MLX; no se citan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se reporta reproducibilidad (ejecuciones byte-idénticas) y paridad numérica, no velocidad.

## Comparativa con modelos similares

No disponible. El repositorio no publica pesos ni resultados de capacidad, por lo que no es comparable en parámetros, contexto o rendimiento con modelos de la misma categoría. La única comparación interna que aporta el autor es de consumo de memoria entre su esquema de una copia con cabeza intercambiable y dos motores residentes.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es un modelo descargable ni ejecutable por sí mismo.
- No se declara licencia, lo que impide evaluar el uso comercial.
- No hay pipeline, idiomas ni formatos de pesos declarados en la ficha de Hugging Face.
- Las cifras de paridad están medidas en cabezas concretas y modelos concretos; el propio autor advierte de que los resultados de una cabeza no son resultados de otra.
- La sesión mixta de chat y decisiones con `kev-native` no ha sido validada ("has not been gated yet").
- `clef-omni` no se ha ejecutado: está en cola.
- Una arquitectura de cabeza genuinamente nueva requiere un port; no basta con el esquema de carga existente.
- No hay información sobre sesgos, riesgo de alucinación ni comportamiento multilingüe, al no existir modelo publicado.
- Cualquier uso en producción exige primero obtener los pesos del modelo base y las cabezas, que este repositorio no proporciona.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/OmenWorks/bend-heads
- `SUPPORT-MAP.md` (referenciado en la model card, ruta relativa dentro del repositorio): no disponible como URL directa en la información proporcionada
- Paper, blog, repositorio de código o demo: no disponibles en la información proporcionada
