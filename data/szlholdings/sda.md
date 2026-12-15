# SZLHOLDINGS/sda

## Resumen

El repositorio `SZLHOLDINGS/sda` en Hugging Face no contiene un modelo de IA, sino un espejo de código y documentación del proyecto SDA (Sensor Data Awareness) de SZL Holdings, sincronizado desde GitHub en el commit `c11ff8aa3c2c`. La model card indica explícitamente que se trata de un mirror de código y documentación y que no incluye pesos de modelo. El proyecto se describe como una "superficie histórica" orientada a detección de anomalías en trayectorias de sensores ruidosos, fusión de observaciones, relaciones de grafo y veredictos consultivos con contexto de recibos.

El repositorio está marcado como FOLDED, ARCHIVE-BOUND y NOT CANONICAL: la autoridad del motor SDA reside ahora en `szl-holdings/khipu-sda-core`. El SDA original se presenta como una superficie de solo lectura para un "operating picture" de sensores, con el ciclo Detect → Fuse → Govern → Verify. No es un modelo generativo ni un checkpoint entrenado, por lo que las métricas habituales de parámetros, contexto o benchmarks no aplican.

Su relevancia es limitada para desarrolladores e investigadores que buscan modelos de IA: se trata de un artefacto de archivo con fines de trazabilidad y procedencia, no de un modelo desplegable. La licencia es Apache-2.0 y el repositorio incluye un servidor Python local (`server.py`) con endpoints de salud (`/livez`, `/readyz`) y una suite de tests con pytest.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; es un mirror de código y documentación) |
| Parametros totales | no disponible (no contiene pesos de modelo) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (el repositorio no contiene pesos) |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni proceso de entrenamiento que describir. El repositorio contiene código Python (servidor local, scripts de atestación de fuente y tests) y documentación. La model card describe un pipeline conceptual Detect → Fuse → Govern → Verify para trayectorias de sensores, relaciones de grafo y veredictos consultivos, pero no especifica algoritmos, modelos subyacentes ni datos de entrenamiento. Las trayectorias empaquetadas y las líneas base de anomalías se declaran como datos de demostración, no como evidencia de precisión operativa.

El proyecto se declara "clean-room implementation informed by public descriptions and permissively licensed research" y aclara que SZL Holdings no está afiliada a True Anomaly. El componente Λ (lambda) se describe como Conjecture 1 y de carácter consultivo; los efectores son simulados. No se documenta ningún proceso de RLHF, DPO ni entrenamiento supervisado.

## Capacidades

- No es un modelo generativo: no hay generación de texto, razonamiento, código, matemáticas ni visión.
- El código del repositorio implementa un servidor local con endpoints de salud (`/livez`, `/readyz`) y verificación de atestación de fuente.
- El endpoint `/readyz` permanece fail-closed sin un `SOURCE_BINDING.json` exacto.
- Incluye una suite de tests que verifica límites de salud, atestación de fuente y denegación de publicación/verificación en estado folded.
- No hay soporte de tool calling, agentes, multi-step reasoning ni capacidades multilingües.
- No hay modo de pensamiento, visión ni audio.

## Casos de uso

- Auditoría de procedencia: inspeccionar localmente el snapshot del repositorio para verificar qué estado tenía el proyecto SDA en el commit `c11ff8aa3c2c` y compararlo con el motor canónico `khipu-sda-core`.
- Archivado histórico: conservar la superficie inversora histórica de SDA y su evidencia de origen sin publicar nada en el Hub, dado que `FOLD.md` desactiva la publicación standalone.
- Verificación de integridad: ejecutar `python -m pytest -q` tras instalar `pytest==9.0.2` y `huggingface_hub==0.36.0` para comprobar que las fronteras de salud y la atestación de fuente se comportan según lo documentado.
- Reproducción de inspección local: clonar el repositorio, arrancar `server.py` con Python 3.12 y consultar `http://127.0.0.1:7860/livez` para confirmar que el servidor local responde sin publicar.
- Estudio de patrones de gobernanza: analizar cómo el proyecto separa la capa consultiva (Λ) de la puerta de política que posee el control, como ejemplo de diseño "control before action, evidence after".
- Referencia para implementaciones clean-room: usar la documentación y los tests como material de referencia sobre cómo estructurar atestación de fuente y verificación de integridad en un proyecto de sensores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no contiene un modelo evaluable; la model card indica explícitamente que los datos empaquetados son de demostración y no constituyen evidencia de precisión operativa. La verificación de recibos solo establece integridad dentro de su ámbito declarado, no precisión de predicción ni efectividad en el mundo real.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica (no hay pesos de modelo).
- GPU recomendadas: no aplica.
- Cabe en consumer GPU: no aplica.
- Opciones de despliegue: servidor local Python 3.12 (`python server.py`) en el puerto 7860; no se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el servidor local reporta `NOT_DEPLOYED` en el estado actual.
- Requisitos de entorno: Python 3.12, `pytest==9.0.2` y `huggingface_hub==0.36.0` para ejecutar la suite de tests.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo de IA y no existen alternativas comparables en la misma categoría (mirrors de código de proyectos de detección de anomalías en sensores). La comparación relevante sería con el motor canónico `szl-holdings/khipu-sda-core`, que asume la autoridad del motor SDA, pero no se dispone de datos de rendimiento de ninguno de los dos.

## Limitaciones y advertencias

- El repositorio no contiene pesos de modelo; no puede usarse para inferencia de IA.
- Está marcado como FOLDED, ARCHIVE-BOUND y NOT CANONICAL: no es una publicación standalone ni una autoridad de publicación.
- El verificador de drift standalone falla en modo fail-closed mientras está folded; el Space histórico no existía en el Hub a fecha de 29 de septiembre de 2026 y las herramientas nunca lo crean ni lo reviven.
- `SPACE_PROVENANCE.json` conserva una observación histórica del 30 de julio de 2026 y sus campos no deben promoverse como estado actual.
- Los datos empaquetados y las líneas base de anomalías son de demostración, no evidencia de precisión operativa.
- No se declara una frontera no clínica ni solo sintética; el uso clínico y el manejo de datos de pacientes o PHI son UNKNOWN.
- Λ permanece como Conjetura 1 y es consultivo; los efectores son simulados y una puerta de política separada posee el control.
- La verificación de recibos solo establece integridad dentro de su ámbito declarado, no precisión ni preparación operativa.
- El repositorio no tiene base de datos de aplicación ni API de escritura; la atestación de fuente no afirma builds reproducibles ni identidad del proceso servidor.
- El snapshot en Hugging Face se tomó el 2026-12-14 y puede estar desactualizado respecto al repositorio de GitHub, que es la fuente de verdad.
- Licencia Apache-2.0: permite uso comercial con atribución, pero el contenido es código y documentación, no un modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/sda
- Repositorio fuente en GitHub: https://github.com/szl-holdings/sda
- Commit del snapshot: https://github.com/szl-holdings/sda/commit/c11ff8aa3c2cb0dae1767ab10a9b102e14afe5a4
- Motor canónico: https://github.com/szl-holdings/khipu-sda-core
- Organización: https://github.com/szl-holdings
- Producto: https://a-11-oy.com
- Prueba: https://a11oy.net
- Política de seguridad: https://github.com/szl-holdings/.github/security/policy
- Registro de fold: FOLD.md (en el repositorio)
- Procedencia histórica del Space: SPACE_PROVENANCE.json (en el repositorio)
- Licencia: LICENSE (en el repositorio)
