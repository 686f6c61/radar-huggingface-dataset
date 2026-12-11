# tpnlabs/tpn-002-base

## Resumen

TPN-002 base es un repositorio de preservación histórica publicado por tpnlabs (True Performance Network) que documenta la procedencia del artefacto base utilizado en la competición tpn-002. No contiene pesos de modelo: el espejo GGUF original fue eliminado de la organización el 23 de noviembre de 2026 porque las competiciones actuales referencian directamente los modelos upstream. El repositorio conserva únicamente los identificadores inmutables (SHA-256 del fichero, revisión fijada del repositorio de origen y cabecera original) para permitir la verificación y reproducción del input histórico.

El modelo subyacente es un derivado de Qwen3.5 de aproximadamente 9.000 millones de parámetros (8.953.803.264 según los safetensors declarados), en la variante "abliterated" de Huihui publicada por mradermacher en formato GGUF F16. La arquitectura corresponde, por tanto, a la familia Qwen3.5, aunque la model card de este repositorio no aporta detalles adicionales sobre capas, atención o composición del dataset de entrenamiento.

Su relevancia es fundamentalmente de trazabilidad: sirve como ancla de reproducibilidad para evaluar resultados antiguos de la competición tpn-002 y para auditar la cadena de derivación hasta el modelo upstream. No es un modelo pensado para despliegue en producción, sino un registro de procedencia con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5; detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 8.953.803.264 (aprox. 8,95 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | el artefacto archivado era F16 (GGUF); no se documentan otras cuantizaciones en este repositorio |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors declarados en metadatos; el artefacto historico era GGUF F16 (17.920.697.728 bytes, SHA-256 55dd915569943104d59d5e3e8f2323a628cfb906d21354f047744a18dd26cd0a) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo. Por la denominacion del artefacto upstream (Huihui-Qwen3.5-9B-abliterated) se infiere que se trata de un transformer denso de la familia Qwen3.5 con aproximadamente 9.000 millones de parametros, sometido a una tecnica de "abliteration" orientada a eliminar comportamientos de rechazo. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset, fases de RLHF/DPO ni innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, etc.).

El repositorio tpn-002-base en si no contiene entrenamiento ni pesos: es un registro de procedencia. La cadena de derivacion documentada es mradermacher/Huihui-Qwen3.5-9B-abliterated-GGUF (revision fijada 419ca34f424adbd9276c09e0271cb6b718e8da1d) como origen del fichero GGUF F16, verificado por coincidencia exacta de SHA-256 LFS.

## Capacidades

- No hay informacion verificada sobre capacidades especificas en la model card de este repositorio.
- Por herencia del modelo upstream (Qwen3.5-9B abliterated) cabria esperar generacion de texto, razonamiento y codigo, pero no se documenta explicitamente.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible. La model card no menciona etiquetas think ni modos extendidos de razonamiento.

## Casos de uso

- Reproduccion de resultados historicos de la competicion tpn-002: descargar el GGUF desde la revision fijada del repositorio upstream y verificar el SHA-256 contra el valor archivado antes de ejecutar las evaluaciones originales.
- Auditoria de procedencia: comprobar que un artefacto en uso deriva exactamente del fichero documentado mediante comparacion de hash, sin necesidad de conservar los 17,9 GB del espejo.
- Trazabilidad en pipelines de evaluacion: integrar la verificacion de hash como paso previo en scripts de benchmark para garantizar que los resultados son comparables entre ejecuciones.
- Archivado de linaje de modelos: usar el repositorio como nodo de una cadena de derivacion (upstream mradermacher -> tpnlabs) en catalogos internos de modelos y auditorias de licencias.
- Referencia para competiciones futuras: servir de plantilla sobre como documentar revisiones fijadas, hashes y relaciones entre repositorios cuando se retiran espejos pesados.
- Docencia y formacion: ejemplo practico de buenas practicas de preservacion de artefactos ML y verificacion criptografica de inputs de evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del artefacto original: el fichero GGUF F16 ocupa 17,9 GB, por lo que requiere al menos ~18-20 GB de VRAM para cargarse completo en GPU, o bien inferencia parcial en CPU/GPU mixta con llama.cpp.
- GPU recomendadas para el artefacto F16: A100 40/80 GB, H100, L40S, RTX A6000 (48 GB). En GPUs de consumo de 24 GB (RTX 3090/4090) cabria solo con cuantizaciones inferiores a F16, que no se documentan en este repositorio.
- Cabe en GPU de consumo: no en F16 con 24 GB o menos; se requeriria cuantizacion Q8 o inferior, no disponible en este repositorio.
- Opciones de despliegue: llama.cpp u Ollama para GGUF; vLLM/TGI solo si se dispone de pesos en safetensors del upstream, no incluidos aqui.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|
| tpn-002-base (este repositorio) | ~8,95 B | no disponible | MIT | No (solo metadatos y hashes) |
| mradermacher/Huihui-Qwen3.5-9B-abliterated-GGUF | ~9 B | no disponible | no disponible en esta informacion | Si (upstream, revision fijada) |
| Qwen3.5-9B (base original de la familia) | ~9 B | no disponible | no disponible en esta informacion | Si (upstream de Huihui) |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no puede usarse directamente para inferencia; hay que acudir al upstream fijado y verificar el SHA-256.
- La variante "abliterated" elimina comportamientos de rechazo del modelo original, lo que incrementa el riesgo de generar contenido danino o no filtrado; no es adecuada para aplicaciones orientadas al usuario sin capas adicionales de moderacion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero inherente a los modelos de ~9 B.
- Sesgos conocidos: no documentados en este repositorio; habria que consultar la model card del upstream.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingue mas alla de la del modelo base.
- Licencia MIT declarada en este repositorio, pero la licencia del modelo upstream (Qwen3.5 y derivados de Huihui/mradermacher) puede imponer condiciones adicionales para uso comercial; verificar antes de desplegar.
- El repositorio esta marcado como "archived": no recibira actualizaciones ni correcciones.
- Fecha de creacion y actualizacion (23 de noviembre de 2026) posterior a la retirada del espejo; cualquier enlace al espejo original estara roto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tpnlabs/tpn-002-base
- Upstream GGUF: https://huggingface.co/mradermacher/Huihui-Qwen3.5-9B-abliterated-GGUF
- Revision fijada del upstream: https://huggingface.co/mradermacher/Huihui-Qwen3.5-9B-abliterated-GGUF/tree/419ca34f424adbd9276c09e0271cb6b718e8da1d
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada.
