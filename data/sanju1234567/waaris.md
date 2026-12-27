# Sanju1234567/waaris

## Resumen

Waaris es un repositorio de Hugging Face publicado por el usuario Sanju1234567 que no contiene un modelo de lenguaje entrenado, sino el material asociado a una demostración web de un asistente conversacional orientado a la gestión de reclamaciones financieras tras un fallecimiento en India. La model card describe una arquitectura de tres sitios estáticos (un hub central y dos simulaciones de entidades financieras) conectados mediante un proxy de modelo y un script de búsqueda que consulta únicamente webs de reguladores oficiales.

El repositorio incluye un experimento de entrenamiento propio documentado en la model card: generación de datos sintéticos con `ml/make_data.py` y ajuste mediante QLoRA sobre Qwen3-8B con `ml/train_kaggle.py`. Este modelo no se emplea en la demostración alojada. El proyecto se presenta explícitamente como "demo only": todas las entidades, personas y cantidades son ficticias.

La relevancia del repositorio es limitada desde el punto de vista de evaluación de modelos: no publica pesos, arquitectura propia, benchmarks ni licencia. Su interés reside en el patrón de diseño para agentes web con contexto privado aislado del modelo (`sly_data`) y confirmación por parte del usuario antes de contactar con cada institución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible como modelo propio; el experimento de la model card emplea QLoRA sobre Qwen3-8B |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se declara arquitectura MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la model card menciona QLoRA para entrenamiento, no cuantizaciones de inferencia) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo propio desplegable. La model card describe una aplicación web compuesta por tres sitios estáticos: Waaris como hub que localiza activos y hace seguimiento de reclamaciones, Sahyadri Demo Bank y Nilgiri Demo Life como entidades simuladas que reciben consultas y registran reclamaciones. La comunicación se articula mediante un proxy de modelo (`proxy/`) y un endpoint de búsqueda (`proxy/api/search.js`) que consulta exclusivamente dominios de reguladores oficiales, con control de orígenes permitidos (`ALLOWED_ORIGINS`) y una clave de API de búsqueda (`TAVILY_API_KEY`).

Como experimento se documenta un pipeline de ajuste supervisado con QLoRA sobre Qwen3-8B: generación de ejemplos sintéticos con `ml/make_data.py` y entrenamiento con `ml/train_kaggle.py` destinado a ejecutarse en Kaggle. La model card indica que este modelo no se utiliza en la demostración alojada. No se detallan número de tokens de entrenamiento, composición del dataset, uso de RLHF o DPO, ni innovaciones técnicas de inferencia. El mecanismo destacado es el aislamiento de datos personales: la identidad viaja como contexto privado (`sly_data`) y nunca atraviesa el modelo, y cada institución se contacta solo tras aprobación del visitante.

## Capacidades

- Orquestación de un flujo agente sobre tres sitios web estáticos simulados.
- Búsqueda en dominios de reguladores oficiales mediante un proxy con lista de orígenes permitidos.
- Aislamiento de datos personales del modelo: PAN, fecha de nacimiento y nombre se gestionan como contexto privado.
- Confirmación explícita del usuario mediante tarjetas de aprobación antes de contactar con cada institución.
- Registro de reclamaciones en ventanas propias de cada institución, devolviendo solo una referencia al hub.
- Referencias de reclamación autodescriptivas que incluyen la fecha, sin necesidad de base de datos.
- Soporte opcional de un modelo real configurable desde los ajustes de la interfaz ("AI model settings").
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión ni audio del repositorio en sí.

## Casos de uso

- Demostración de agentes web regulados: sirve como plantilla para prototipar asistentes que consultan webs institucionales con aprobación explícita del usuario, aislando los datos personales del modelo.
- Prototipado de flujos de reclamación multi-institución: el diseño de tres sitios (hub, banco, aseguradora) se replica para escenarios de sucesiones, seguros o pensiones.
- Pruebas de no filtración de datos privados: la suite `tests/e2e.cjs` verifica en Chromium con un modelo guionizado que ningún valor privado alcanza el modelo, utilizable como banco de pruebas de cumplimiento.
- Búsqueda restringida a fuentes oficiales: el proxy `proxy/api/search.js` con `ALLOWED_ORIGINS` y rechazo de consultas con datos personales puede reutilizarse como capa de búsqueda para asistentes de atención ciudadana.
- Integración con modelos propios mediante el proxy: el punto de conexión `--proxy http://127.0.0.1:8099/v1` permite evaluar modelos locales frente a la interfaz sin modificar el código de los sitios.
- Experimentación con QLoRA sobre Qwen3-8B: el pipeline `ml/make_data.py` + `ml/train_kaggle.py` sirve como ejemplo de ajuste fino de bajo rango con datos sintéticos para un dominio administrativo concreto.
- Validación de arquitecturas estáticas sin base de datos: el esquema de referencias autodescriptivas con fecha incorporada permite desplegar demos sin infraestructura de persistencia.
- Referencia de diseño para retos de "agentic web": la documentación compara tres enfoques (sitios estáticos, backend por institución, todo en un sitio) y justifica la opción elegida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio no empaqueta pesos; el modelo de la demo se selecciona en los ajustes de la interfaz.
- Modelo experimental Qwen3-8B con QLoRA: el entrenamiento se documenta para Kaggle, lo que implica GPU de 16 GB o superior; no se especifican requisitos de inferencia.
- GPU recomendadas: no disponibles.
- Ejecución en GPU de consumo: no documentada.
- Opciones de despliegue del repositorio: servidor estático `serve_site.mjs` (Node.js) para los tres sitios, proxy de modelo en `proxy/` y proxy de búsqueda `proxy/api/search.js`.
- Opciones de despliegue del Qwen3-8B ajustado: no disponibles.
- Latencia y throughput estimados: no disponibles.
- Puertos de la demo local: hub en 8080, banco en 8081 (`--open-as localhost`), aseguradora en 8083.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Waaris (Sanju1234567) | Repositorio de demo web, no un modelo | No disponible | No disponible | No disponible | Repositorio en Hugging Face con 0 descargas y 0 likes al publicarse |
| Qwen3-8B | LLM base citado como punto de partida del experimento QLoRA | 8 B | No disponible en la información | No disponible en la información | Disponible públicamente |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se identifican en la información proporcionada modelos comparables publicados bajo el identificador `Sanju1234567/waaris`.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni artefactos de modelo: no puede evaluarse como un LLM.
- La model card califica explícitamente la aplicación como demostración: todas las instituciones, personas e importes son ficticios.
- Licencia no disponible: no pueden establecerse condiciones de uso comercial ni de redistribución.
- Idiomas no declarados: no hay garantía de cobertura multilingüe más allá del inglés que aparece en la documentación.
- El modelo experimental de la demostración es QLoRA sobre Qwen3-8B, entrenado con datos sintéticos, y no se usa en el despliegue alojado.
- El proxy de búsqueda requiere `TAVILY_API_KEY` y `ALLOWED_ORIGINS`; sin estas variables la búsqueda en reguladores no funciona.
- La model card enumera apartados pendientes: hosting, despliegue sin clave del proxy de modelo, prueba con un modelo real, partición móvil, script de validación del reto y vídeo.
- La prueba e2e se ejecuta con un modelo guionizado, no con un modelo real: el comportamiento con modelos generativos no está validado.
- El repositorio no declara sesgos, riesgos de alucinación ni limitaciones de contexto con datos empíricos; cualquier advertencia al respecto carece de base publicada.

## Enlaces

- Hugging Face: https://huggingface.co/Sanju1234567/waaris
- Repositorio de código citado en la model card: https://github.com/cognizant-ai-labs/agentic-web
- Documentación del pipeline experimental (sin enlace directo publicado en la información disponible): `ml/make_data.py`, `ml/train_kaggle.py`
- Proxy de búsqueda (sin URL pública publicada en la información disponible): `proxy/api/search.js`
