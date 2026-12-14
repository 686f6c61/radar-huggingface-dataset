# yanguanyue/DFTA-baselines

## Resumen

DFTA-baselines es un repositorio de artefactos de investigación publicado por el usuario yanguanyue en Hugging Face, no un modelo generativo único. Contiene los checkpoints completos y las copias de configuración de los métodos de comparación empleados en los experimentos del proyecto DFTA, centrado en generación de imágenes médicas dermatológicas. El repositorio agrupa ejecuciones sobre HAM10000 y sobre los conjuntos cruzados ISIC2017 y Dermofit, con métodos como ArSDM, ControlNet, Derm-T2IM, DFMGAN, DreamBooth, LesionGen, LF-VAR, Siamese, skin-disease-diffusion y T2I-Adapter.

El propósito declarado es la preservación de artefactos experimentales: pesos completos, estados de entrenamiento y respaldos de configuración, excluyendo explícitamente puntuaciones de evaluación, tablas de métricas, registros, previsualizaciones de entrenamiento y conjuntos de datos en bruto. No se trata de un sistema clínicamente validado ni de un paquete listo para producción, sino de material de reproducibilidad para investigación.

La relevancia actual es acotada: sirve a quienes quieran reproducir o auditar las líneas base del trabajo DFTA. Al no existir una model card con arquitectura, parámetros o contexto definidos, y al tratarse de un agregado heterogéneo de pesos de terceros, la ficha solo puede documentar su estructura, su tamaño (148,4 GB) y sus condiciones de licencia, que son las de cada método original.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (agregado de múltiples métodos de difusión y generación de imagen; no se especifica una arquitectura única) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | no disponible como licencia única; cada método, modelo base y dependencia conserva su licencia original. La declaración CC BY-NC 4.0 de DFTA se aplica solo al contenido propiedad del autor de DFTA |
| Formato de pesos | safetensors, junto con archivos de estado de entrenamiento y configuraciones (librería diffusers) |

## Arquitectura y entrenamiento

No se documenta una arquitectura propia. El repositorio es una colección de checkpoints de métodos de comparación, la mayoría basados en modelos de difusión para generación de imágenes (ControlNet, DreamBooth, T2I-Adapter, entre otros), aplicados a la síntesis de imágenes dermatológicas. La organización interna distingue `ham10000/<method>/` para las ejecuciones originales sobre HAM10000 y `cross-dataset/<dataset>/<experiment>/<method>/` para ISIC2017 y Dermofit.

No se aportan datos sobre número de tokens, composición del dataset de entrenamiento, ni sobre uso de RLHF o DPO, que además no aplican de forma estándar a este tipo de modelos de difusión. El autor indica que se preservan estados completos de entrenamiento y variantes de modelo cuando están presentes, de modo que varios archivos no son necesariamente redundantes. Incluye un `backup_manifest.json` con inventario de rutas originales y hashes SHA-256 para restauración, y una carpeta `restore/` con un ayudante de descarga que verifica checksums.

## Capacidades

- Generación de imágenes médicas sintéticas en el dominio dermatológico, heredada de los métodos de difusión incluidos.
- Reproducción de líneas base experimentales para comparación de métodos de aumento o síntesis de datos.
- Restauración verificable de artefactos mediante manifiesto de checksums SHA-256.
- Conservación de estados de entrenamiento completos para reanudar o auditar ejecuciones.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idioma declarado: inglés).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Reproducción de experimentos DFTA: descargar los checkpoints de cada método y reejecutar las comparaciones sobre HAM10000 con las mismas configuraciones respaldadas, lo que permite verificar resultados publicados.
- Auditoría de líneas base: comparar los pesos de ArSDM, ControlNet, Derm-T2IM, DFMGAN, DreamBooth, LesionGen, LF-VAR, Siamese, skin-disease-diffusion y T2I-Adapter en igualdad de condiciones experimentales.
- Validación de integridad de artefactos: usar `backup_manifest.json` y el ayudante de `restore/` para comprobar que una copia local coincide bit a bit con la publicada.
- Estudio de transferencia entre conjuntos: emplear las ejecuciones de `cross-dataset/` sobre ISIC2017 y Dermofit para analizar el comportamiento de cada método fuera de su dominio de entrenamiento.
- Investigación en aumento de datos dermatológicos: generar imágenes sintéticas con los métodos incluidos para estudiar su efecto en el entrenamiento de clasificadores de lesiones cutáneas.
- Docencia y formación: disponer de un conjunto de checkpoints heterogéneos para explicar diferencias entre familias de modelos generativos aplicados a imagen médica.
- Reanudación de entrenamientos: aprovechar los estados completos de entrenamiento preservados para continuar ajustes sin partir de cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor excluye explícitamente las puntuaciones de evaluación y las tablas de métricas del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del método concreto y del tamaño de cada checkpoint, no documentado.
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no disponible; el tamaño total del repositorio (148,4 GB) no implica que un único método lo requiera, pero no se detalla la huella por checkpoint.
- Opciones de despliegue: la librería declarada es diffusers, por lo que el uso previsto es mediante pipelines de Hugging Face Diffusers; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que además no son aplicables a modelos de difusión de imagen.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DFTA-baselines (este repo) | Agregado de checkpoints de difusión para imagen médica | no disponible | no disponible | Mixta, por método | Hugging Face, 148,4 GB |
| DFTA-10000-steps | Checkpoints DFTA y de ablación | no disponible | no disponible | CC BY-NC 4.0 (contenido del autor DFTA) | Hugging Face |
| DFTA-generated-results | Conjunto de imágenes generadas (acceso privado autorizado) | no aplica | no aplica | no disponible | Hugging Face Datasets |

No se dispone de datos de rendimiento que permitan una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- No es un modelo único ni un sistema listo para producción: es un archivo de artefactos de investigación.
- No está validado clínicamente; el propio autor lo advierte y excluye cualquier uso clínico.
- Licencias heterogéneas: no existe una licencia CC única que cubra los pesos de terceros; es obligatorio revisar los términos de cada método y modelo base antes de usar o redistribuir.
- Las notas en `licenses/` no constituyen un inventario exhaustivo de todas las licencias incorporadas; la ausencia de un aviso no autoriza a relicensear un método.
- La declaración CC BY-NC 4.0 de DFTA cubre solo el contenido propiedad del autor de DFTA, lo que restringe usos comerciales de ese contenido.
- Riesgo de sesgo y de alucinación visual: los datos subyacentes (HAM10000, ISIC2017, Dermofit) tienen distribuciones demográficas y de adquisición limitadas, lo que puede sesgar las imágenes sintéticas.
- Idiomas soportados limitados al inglés en la metadata.
- El repositorio no incluye el entorno de ejecución completo; la reproducibilidad depende de reconstruir dependencias externas.
- Las subidas parciales anteriores a la etiqueta `backup-2026-10-23` pueden estar incompletas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yanguanyue/DFTA-baselines
- Código: https://github.com/yanguanyue/DFTA-
- Checkpoints DFTA y de ablación: https://huggingface.co/yanguanyue/DFTA-10000-steps
- Imágenes generadas (privado, acceso autorizado): https://huggingface.co/datasets/yanguanyue/DFTA-generated-results
