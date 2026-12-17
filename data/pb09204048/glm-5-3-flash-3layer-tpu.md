# pb09204048/GLM-5.3-Flash-3layer-TPU

## Resumen

GLM-5.3-Flash-3layer-TPU es un checkpoint no oficial y reducido en profundidad del modelo zai-org/GLM-5.3-Flash, publicado por el usuario pb09204048 en Hugging Face. Se trata de una copia de solo tres capas del decodificador original, creada específicamente para pruebas de integración de software y no para inferencia de calidad. El autor advierte explícitamente de que saltar capas destruye el cómputo entrenado y que la salida será pobre.

El checkpoint conserva los tensores originales con sus valores, anchuras, expertos y formatos de almacenamiento intactos, pero mapea los IDs de decodificador [0, 3, 4] del modelo fuente a [0, 1, 2] en la copia. Se omitieron las capas auxiliares de predicción del siguiente token. El repositorio ocupa 19,1 GB y declara 16.934.372.194 parámetros en los metadatos del Hub, lo que refleja que las capas retenidas mantienen su anchura completa.

Su relevancia es limitada: no es un modelo desplegable ni comparable en rendimiento, sino un artefacto de CI para validar software de integración con arquitecturas GLM5_next en entornos TPU. La licencia declarada es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con decodificador de 3 capas (copia reducida en profundidad de GLM-5.3-Flash); four-stream mHC, linear KDA con MLP denso, indexed sparse attention con MoE y linear KDA con MoE |
| Parametros totales | 16.934.372.194 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp8 (formato declarado en tags); no se detallan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint deriva de zai-org/GLM-5.3-Flash y conserva su arquitectura original en las capas retenidas: un decodificador con four-stream mHC, atención lineal KDA con MLP denso, atención dispersa indexada con MoE y una segunda etapa de KDA con MoE. Los IDs de decodificador [0, 3, 4] del modelo fuente se mapean en orden a [0, 1, 2] en esta copia, con numeración base cero. Se actualizaron la profundidad del decodificador, los schedules de capas y los nombres de tensores, y se omitieron las capas auxiliares de predicción del siguiente token.

No se ha realizado ningún entrenamiento adicional: los tensores retenidos mantienen sus valores, anchuras, expertos y formatos de almacenamiento originales. El archivo selection.json del repositorio fija la revisión, el mapeo y los hashes SHA-256. El autor indica que esta subida por sí sola no establece compatibilidad de entrenamiento ni de servicio en TPU, y que deben revisarse los archivos Python upstream antes de permitir código remoto. No hay información disponible sobre tokens de entrenamiento, composición del dataset ni técnicas de alineación como RLHF o DPO.

## Capacidades

- Generación de texto: nominalmente heredada de la arquitectura GLM-5.3-Flash, pero el autor advierte de que la salida será pobre al haber eliminado capas entrenadas.
- Razonamiento, código y matemáticas: no verificables en este checkpoint; no se han publicado evaluaciones.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (el campo de idiomas del Hub está vacío).
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Uso previsto: pruebas de integración de software y validación de pipelines de CI con arquitecturas GLM5_next.

## Casos de uso

- Pruebas de integración en CI: el checkpoint permite validar que un runtime compatible carga correctamente pesos safetensors con la arquitectura glm5_next y el mapeo de capas declarado, fijando la revisión del snapshot para reproducibilidad.
- Validación de cargadores de pesos: sirve para comprobar que el software de carga interpreta correctamente nombres de tensores, anchuras y formatos fp8 tras el remapeo de IDs de decodificador.
- Verificación de memoria en aceleradores: al conservar las anchuras completas de las capas retenidas, permite estimar requisitos de memoria de los tensores originales antes de desplegar el modelo completo.
- Pruebas de compatibilidad de precisión fp8: útil para comprobar que el pipeline de cuantización y carga en fp8 funciona de extremo a extremo en el runtime objetivo.
- Integración de código remoto: permite revisar y probar el flujo de carga de archivos Python upstream en un entorno controlado antes de autorizar su ejecución.
- Smoke tests de API de inferencia: puede emplearse para comprobar que los endpoints de servicio responden y devuelven tensores con las formas esperadas, sin evaluar la calidad del texto generado.
- No es adecuado para comparativas de calidad de inferencia ni como modelo desplegado en producción, según indica el propio autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 19,1 GB en safetensors con formato fp8; la memoria necesaria en acelerador debe verificarse según el runtime y la precisión soportada, ya que las capas retenidas mantienen anchura completa.
- GPU recomendadas: no disponible; el autor indica que debe comprobarse la memoria del acelerador y el soporte del modelo original y su precisión antes de ejecutar.
- Compatibilidad con GPU de consumo: no disponible; el tamaño de 19,1 GB en fp8 sugiere que no cabe en GPU de consumo de gama media sin cuantización adicional, pero no hay datos confirmados.
- Opciones de despliegue: no disponible; el autor señala que esta subida no establece compatibilidad de entrenamiento ni de servicio en TPU, y recomienda usar un runtime compatible apuntando al directorio del snapshot.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash-3layer-TPU (este checkpoint) | 16.934.372.194 (metadatos Hub) | no disponible | no evaluado; salida pobre por diseño | MIT | Hugging Face, 0 descargas |
| zai-org/GLM-5.3-Flash (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros checkpoints reducidos de pruebas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Checkpoint no oficial: no procede de zai-org y no cuenta con validación del autor original.
- Calidad de salida degradada por diseño: al eliminar capas entrenadas se destruye el cómputo aprendido; el autor advierte de que la salida será pobre.
- No usar para comparativas de calidad de inferencia ni como modelo desplegado en producción.
- No establece compatibilidad de entrenamiento ni de servicio en TPU por sí solo.
- Riesgo de ejecución de código remoto: deben revisarse los archivos Python upstream antes de permitir su carga.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no evaluado; irrelevante para el uso previsto de pruebas de integración.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: MIT declarada, con términos upstream incluidos en el archivo LICENSE del repositorio; se recomienda revisar dichos términos antes de uso comercial.
- Cero descargas y cero likes en el Hub: sin evidencia de uso comunitario ni mantenimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pb09204048/GLM-5.3-Flash-3layer-TPU
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Revisión fijada del modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash/tree/46a050bec13002ad29ee795c16e61cf4fa3c4a9c
- Mapeo y hashes: selection.json en el repositorio del checkpoint
- Licencia: LICENSE en el repositorio del checkpoint
