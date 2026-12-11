# zuoym15/OMNI-DC

## Resumen

OMNI-DC es un conjunto de checkpoints de investigación publicados por el usuario zuoym15 como espejo en Hugging Face de los artefactos del proyecto OMNI-DC, cuyo repositorio de referencia es `princeton-vl/OMNI-DC` en GitHub. No se trata de un modelo de lenguaje generativo al uso, sino de pesos entrenados vinculados a una línea de investigación académica (el prefijo del repositorio sugiere el grupo de visión por computador de Princeton). El repositorio se limita a preservar los ficheros originales sin modificarlos y remite a un manifiesto (`source-manifest.json`) con los identificadores y tamanos de los ficheros alojados originalmente en Google Drive.

El artefacto contiene 420.737.025 parámetros en formato safetensors, con un tamano de repositorio de 7,0 GB, lo que sugiere pesos en precisión de 16 bits o una mezcla de varios checkpoints. La model card no documenta arquitectura, contexto, idiomas ni licencia; únicamente indica que el código, los modelos y los datasets originales conservan sus propios términos de uso y que este espejo no asigna una licencia nueva.

Su relevancia es, por tanto, la de un artefacto de reproducibilidad para investigadores que quieran replicar los resultados del proyecto OMNI-DC sin depender de enlaces a Google Drive. No debe evaluarse como un modelo de propósito general: carece de pipeline declarado, de documentación de uso y de cualquier dato de rendimiento publicado en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 420.737.025 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF, AWQ, GPTQ ni similares) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (el espejo no asigna licencia; los terminos originales del proyecto prevalecen) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 7,0 GB |
| Pipeline declarado | no disponible |
| Fecha de creacion | 2025-11-03 |
| Ultima actualizacion | 2026-12-11 |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura en la documentación proporcionada. La model card únicamente describe el repositorio como un espejo de artefactos de investigación del proyecto OMNI-DC, sin detallar si se trata de un transformer, una arquitectura híbrida, un modelo de difusión, un modelo de visión o un componente de un sistema mayor. El número de parámetros (420,7 M) es coherente con modelos de visión o de difusión de escala media, pero esto es una inferencia y no un dato confirmado.

Tampoco hay datos sobre el corpus de entrenamiento, el número de tokens procesados, la composición del dataset ni sobre si se aplicaron técnicas de alineación como RLHF o DPO. El README remite a `source-manifest.json` para los identificadores y tamanos de los ficheros originales, y al repositorio de GitHub del proyecto para la documentación de uso y la atribución. Cualquier innovación técnica (atención lineal, decodificación especulativa, etc.) queda fuera del alcance de la información disponible.

## Capacidades

- No se documentan capacidades funcionales en la información proporcionada.
- No consta soporte de tool calling ni de function calling.
- No consta soporte de agentes ni de razonamiento multi-paso.
- No consta información sobre capacidades multilingües.
- No consta modo de razonamiento explícito (thinking mode), visión, audio ni ninguna otra modalidad.
- El repositorio se limita a preservar checkpoints de investigación; el uso previsto debe consultarse en el repositorio de GitHub del proyecto original.

## Casos de uso

- Reproduccion de resultados academicos: descargar los checkpoints para replicar los experimentos publicados en el proyecto OMNI-DC, usando el manifiesto `source-manifest.json` para verificar la integridad de los ficheros frente a los originales.
- Auditoria de artefactos de investigacion: comparar los pesos alojados en el espejo con los del Google Drive original para detectar corrupciones o modificaciones, dado que el autor declara que los ficheros se preservan sin modificar.
- Archivado a largo plazo: mantener una copia estable de los pesos en Hugging Face cuando los enlaces a Google Drive puedan caducar o sufrir restricciones de cuota, algo habitual en artefactos de investigación.
- Integracion en pipelines de evaluacion academicos: incorporar los checkpoints a un banco de pruebas interno que consuma safetensors directamente, siempre que el repositorio de GitHub documente la interfaz de carga.
- Docencia y formacion: usar los pesos como material de estudio en cursos de visión por computador o de aprendizaje profundo, con la debida atribución al proyecto original.
- Base para experimentos derivados: partir de estos checkpoints para fine-tuning o comparación de métodos, sujeto a los términos de uso del proyecto original, que este espejo no sustituye.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 420,7 M de parámetros, los pesos en fp16 ocupan aproximadamente 0,84 GB; en fp32, unos 1,68 GB. A ello hay que sumar memoria para activaciones, que depende de la arquitectura y del tamano de entrada, ambos no documentados.
- GPU recomendadas: no disponible. Por tamano, cualquier GPU con al menos 4-8 GB de VRAM podría alojar los pesos, pero se desconoce el pico real de memoria durante la inferencia.
- GPU de consumo: previsiblemente cabe en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores, así como en Apple Silicon con memoria unificada suficiente; no obstante, es una estimación basada solo en el recuento de parámetros.
- Opciones de despliegue: no disponible. El repositorio no documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; al ser un artefacto de investigación, el código de carga debe tomarse del repositorio de GitHub del proyecto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no permite identificar la categoria funcional del modelo (visión, difusión, lenguaje u otra), por lo que no es posible establecer una comparación rigurosa con alternativas de la misma clase.

## Limitaciones y advertencias

- Ausencia total de documentación: la model card no describe arquitectura, uso, entradas, salidas ni limitaciones, lo que impide un despliegue responsable sin consultar el repositorio original.
- Licencia no disponible: el espejo no asigna licencia nueva y los términos del proyecto original prevalecen. Antes de cualquier uso comercial es obligatorio revisar las condiciones del repositorio `princeton-vl/OMNI-DC` y de los datasets asociados.
- Riesgo de alucinación: no evaluable, al no tratarse de un modelo generativo documentado.
- Sesgos conocidos: no disponibles; no se documenta ningún análisis de sesgo.
- Idiomas y contexto: no disponibles.
- Integridad de los artefactos: el autor declara que los ficheros se preservan sin modificación, pero conviene verificar los hashes frente al manifiesto antes de usarlos en producción o en publicaciones.
- Procedencia: se trata de un espejo de terceros, no del repositorio oficial del proyecto; para atribución y citación debe acudirse siempre a la fuente original.
- Sin métricas de rendimiento: no hay benchmarks que permitan estimar calidad, por lo que no se recomienda su uso en sistemas en producción sin una evaluación propia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zuoym15/OMNI-DC
- Proyecto original en GitHub: https://github.com/princeton-vl/OMNI-DC
- Manifiesto de origen de los ficheros: `source-manifest.json` dentro del repositorio de Hugging Face
