# zook4/threshold-rule-scope

## Resumen

Threshold Rule Scope es un clasificador de texto en inglés desarrollado por el usuario zook4, publicado en Hugging Face bajo el identificador `zook4/threshold-rule-scope`. Su tarea es muy concreta: dada la descripción en lenguaje natural de una regla de proyecto de Cursor (el editor de código con IA), sugiere uno de cinco modos de activación: `always_apply`, `specific_files`, `intelligent_apply`, `manual` o `needs_review`.

No es un modelo de lenguaje generativo ni una red neuronal profunda: se trata de un clasificador estadístico ligero basado en pesos de unigramas y bigramas aprendidos de 40 ejemplos sintéticos escritos a mano. Su relevancia radica en que se ejecuta íntegramente en el navegador o en Node.js sin dependencias de GPU, lo que lo hace adecuado para herramientas de desarrollador con inferencia local y coste prácticamente nulo.

El modelo está orientado exclusivamente a inglés y a un dominio muy estrecho (reglas de Cursor), por lo que su utilidad fuera de ese contexto es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador estadístico de texto con pesos de unigramas y bigramas (no es una red neuronal) |
| Parametros totales | No disponible (los pesos se almacenan en `model.json`; no se indica el recuento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (clasificación por tokens con unigramas y bigramas; no se especifica ventana) |
| Tipos de cuantizacion | No aplica (pesos en JSON, sin cuantización) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | No disponible |
| Formato de pesos | JSON (`model.json`) con lógica de inferencia en `classifier.mjs` (JavaScript/ESM) |

## Arquitectura y entrenamiento

El modelo no emplea un transformer ni una red neuronal: es un clasificador de bolsa de palabras con características de unigramas y bigramas. Aprende pesos a partir de 40 ejemplos sintéticos escritos a mano en inglés, utilizando recuentos de tokens suavizados (smoothed token counts). La inferencia se realiza mediante el módulo `classifier.mjs`, que carga `model.json` y devuelve la etiqueta sugerida.

Una innovación destacable es su mecanismo de abstención: cuando las dos etiquetas con mayor puntuación están próximas entre sí o existe poca evidencia discriminante, el modelo devuelve `needs_review` en lugar de forzar una clasificación. El repositorio incluye los ejemplos de entrenamiento, el entrenador, las entradas de evaluación y los resultados individuales, lo que facilita la auditoría del comportamiento.

## Capacidades

- Clasificación de texto en inglés en cinco etiquetas: `always_apply`, `specific_files`, `intelligent_apply`, `manual` y `needs_review`.
- Sugerencia del modo de activación de una regla de proyecto de Cursor a partir de su descripción en prosa.
- Abstención explícita (`needs_review`) ante ambigüedad o evidencia insuficiente.
- Inferencia en navegador y en Node.js 20 o superior sin GPU ni dependencias externas.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües.
- No genera globs fiables a partir de prosa (limitación declarada por el autor).

## Casos de uso

- Asistente de configuración de reglas en Cursor: al crear una regla nueva, el modelo sugiere si debe aplicarse siempre, a archivos concretos, de forma inteligente o manualmente, reduciendo la fricción de configuración para el desarrollador.
- Herramienta de linting de reglas de proyecto: un script en Node.js puede recorrer el directorio `.cursor/rules` y clasificar cada regla para detectar configuraciones incoherentes o que requieran revisión manual.
- Demo interactiva en navegador: el espacio de Hugging Face permite probar la clasificación sin instalar nada, útil para validar el comportamiento antes de integrarlo en un flujo de trabajo.
- Integración en pipelines de CI/CD: al ser un módulo JavaScript sin dependencias, puede ejecutarse en un paso de CI para validar que las reglas versionadas en el repositorio tienen modos de activación coherentes con su descripción.
- Filtro previo en herramientas de gestión de reglas: antes de aplicar automáticamente una regla, el clasificador puede marcar como `needs_review` aquellas cuya descripción sea ambigua, evitando activaciones erróneas.
- Punto de partida para clasificadores de dominio específico: el repositorio incluye el entrenador y los datos, por lo que sirve como plantilla para entrenar clasificadores ligeros similares en otros dominios de herramientas de desarrollador.

## Benchmarks y rendimiento

| Conjunto de evaluación | Resultado |
|---|---|
| Conjunto sintético de sanity (reglas con alcance definido) | 12 de 12 correctas |
| Conjunto sintético de sanity (casos de revisión) | 3 de 3 devueltas como `needs_review` |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las cifras anteriores provienen de un conjunto sintético de sanity del mismo dominio estrecho que el entrenamiento; no se han evaluado repositorios reales de Cursor ni entradas en idiomas distintos del inglés.

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia es puramente CPU en JavaScript.
- GPU recomendadas: no aplica.
- Cabe en cualquier equipo con Node.js 20 o superior, o en cualquier navegador moderno.
- Opciones de despliegue: ejecución local con Node.js (`classifier.mjs` + `model.json`), demo en Hugging Face Spaces y uso en navegador mediante `browser-inference`.
- Latencia y throughput: no disponibles en la información proporcionada; por la naturaleza del modelo (unigramas y bigramas en JSON), se espera una latencia muy baja, pero no hay cifras publicadas.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de clasificación de reglas de Cursor ni clasificadores ligeros con el mismo propósito y formato de despliegue.

## Limitaciones y advertencias

- Entrenado con solo 40 ejemplos sintéticos en inglés; el riesgo de sobreajuste al dominio estrecho es alto.
- No se ha evaluado con repositorios reales de Cursor ni con entradas en idiomas distintos del inglés.
- No genera globs fiables a partir de prosa; para reglas con múltiples disparadores, la recomendación debe revisarse manualmente.
- La licencia no está disponible, por lo que no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de integrarlo en producción.
- El modelo puede abstenerse con frecuencia (`needs_review`) ante descripciones ambiguas, lo que exige un flujo de revisión humana.
- Al ser un clasificador estadístico sin comprensión semántica profunda, puede verse afectado por vocabulario fuera de distribución y por formulaciones poco convencionales.
- No debe usarse fuera del dominio de reglas de Cursor en inglés sin reentrenamiento o validación previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zook4/threshold-rule-scope
- Demo en navegador (Space): https://huggingface.co/spaces/zook4/atlas-dev-models
- Threshold developer rule pack: https://usethreshold.co/?utm_source=huggingface&utm_medium=referral&utm_campaign=threshold_rule_scope&utm_content=model_card
