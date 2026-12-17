# pb09204048/DeepSeek-V4-Flash-4layer-TPU

## Resumen

DeepSeek-V4-Flash-4layer-TPU es un checkpoint no oficial del modelo DeepSeek-V4-Flash publicado por el usuario pb09204048 en Hugging Face. Se trata de una copia con profundidad reducida a 4 capas del decodificador original, pensada exclusivamente para pruebas de integración de software (CI) y no para inferencia de calidad. El autor advierte explícitamente de que saltar capas destruye el cómputo entrenado y que la salida será deficiente.

El modelo conserva los tensores originales del modelo base deepseek-ai/DeepSeek-V4-Flash (valores, anchuras, expertos y formatos de almacenamiento), pero remapea los IDs de decodificador [0, 2, 3, 4] a [0, 1, 2, 3] y omite las capas auxiliares de predicción del siguiente token. El repositorio ocupa 16,4 GB y usa pesos en safetensors en precisión de 8 bits (fp8).

Su relevancia es limitada: sirve como fixture de pruebas para validar runtimes compatibles con la arquitectura DeepSeek-V4 (incluido soporte TPU) sin necesidad de cargar el modelo completo. No debe emplearse como modelo desplegado ni para comparativas de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con four-stream mHC, atención local y comprimida con hash routing y learned routing (ratios de compresión 128 y 4) |
| Parametros totales | no disponible (el recuento del Hub no está verificado y no debe inferirse) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit, fp8 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint deriva de deepseek-ai/DeepSeek-V4-Flash y mantiene su arquitectura de decodificador con four-stream mHC (multi-head compression), atención local y atención comprimida con hash routing, seguida de etapas de compresión con ratios 128 y 4 y learned routing. La copia reduce la profundidad a 4 capas: los IDs de decodificador originales [0, 2, 3, 4] se mapean en orden a [0, 1, 2, 3] con numeración base cero. Se actualizaron la profundidad del decodificador, los schedules de capas y los nombres de tensores, y se omitieron las capas auxiliares de predicción del siguiente token.

Los tensores retenidos conservan sus valores, anchuras, expertos y formatos de almacenamiento originales. El archivo selection.json documenta la revisión fijada, el mapeo y los hashes SHA-256. No se ha realizado ningún entrenamiento adicional: es un recorte estructural de un modelo ya entrenado, por lo que el autor indica que el cómputo entrenado queda destruido y la calidad de salida es pobre. No hay información disponible sobre tokens de entrenamiento, composición del dataset ni métodos de alineación (RLHF/DPO) del modelo base en la información proporcionada.

## Capacidades

- Generación de texto: nominalmente heredada de la arquitectura base, pero degradada por el recorte de capas; el autor desaconseja su uso para evaluar calidad.
- Razonamiento, código y matemáticas: no verificables en este checkpoint; el recorte de profundidad impide esperar un comportamiento comparable al modelo base.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no especificados).
- Capacidad especial: checkpoint de prueba para integración de software y validación de runtimes compatibles con DeepSeek-V4, incluido soporte TPU.

## Casos de uso

- Pruebas de integración continua (CI) de runtimes: cargar el snapshot fijado por revisión en un pipeline de CI para verificar que el runtime parsea correctamente los nombres de tensores, el mapeo de capas y los formatos fp8/safetensors sin desplegar el modelo completo de 16,4 GB en cada ejecución.
- Validación de soporte TPU: comprobar que el stack de ejecución en TPU reconoce la arquitectura four-stream mHC y los schedules de capas remapeados antes de invertir en pruebas con el modelo completo.
- Test de carga de pesos en fp8: verificar que el loader del framework maneja correctamente tensores en 8 bits y anchuras de expertos heredadas del modelo base.
- Fixture de pruebas de memoria: usar el checkpoint recortado para medir consumo de memoria del runtime y detectar fugas o errores de asignación con un tamaño manejable.
- Verificación de remapeo de capas: comprobar que las herramientas de inspección de modelos (visores de safetensors, scripts de conversión) interpretan correctamente la correspondencia [0, 2, 3, 4] → [0, 1, 2, 3].
- Pruebas de reproducibilidad: fijar la revisión del snapshot y los hashes SHA-256 de selection.json para garantizar que las pruebas de integración producen resultados deterministas entre ejecuciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no debe usarse para comparativas de calidad de inferencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repo es de 16,4 GB en fp8, pero el recuento de parámetros no está verificado y no debe inferirse el consumo a partir de él.
- GPU recomendadas: no disponible. El autor recomienda comprobar la memoria del acelerador y el soporte del modelo original y de la precisión antes de ejecutar.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: runtime compatible con la arquitectura DeepSeek-V4 y con pesos safetensors en fp8; el autor señala que esta subida por sí sola no establece compatibilidad de entrenamiento ni de serving en TPU.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4-Flash-4layer-TPU (este) | no disponible | no disponible | MIT | Hugging Face (pb09204048) | Checkpoint de prueba con 4 capas; salida degradada |
| deepseek-ai/DeepSeek-V4-Flash | no disponible | no disponible | no disponible en la información proporcionada | Hugging Face (deepseek-ai) | Modelo base original; fuente de los tensores |
| Otros modelos de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- El recorte a 4 capas destruye el cómputo entrenado: el autor advierte de que la salida será pobre y de que no debe usarse para comparativas de calidad ni como modelo desplegado.
- No es un modelo oficial: es una copia no oficial publicada por un tercero (pb09204048); la autoría y el crédito corresponden a deepseek-ai.
- El recuento de parámetros del Hub no está verificado; no deben inferirse tamaño de pesos ni requisitos de VRAM a partir de él.
- La subida no establece por sí sola compatibilidad de entrenamiento ni de serving en TPU; hay que verificar el soporte del runtime.
- Riesgo de alucinación: no evaluado en este checkpoint; presumiblemente elevado por la degradación estructural.
- Sesgos e idiomas: no disponibles; no se especifican idiomas soportados.
- Licencia MIT para este checkpoint, con términos upstream en el archivo LICENSE; revisar los archivos Python upstream antes de permitir código remoto.
- Uso comercial: la licencia MIT lo permitiría formalmente, pero el modelo no es funcional para producción por su degradación deliberada.

## Enlaces

- Hugging Face: https://huggingface.co/pb09204048/DeepSeek-V4-Flash-4layer-TPU
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash/tree/60d8d70770c6776ff598c94bb586a859a38244f1
- Archivo de selección y hashes: selection.json (incluido en el repositorio)
- Licencia: LICENSE (incluido en el repositorio)
