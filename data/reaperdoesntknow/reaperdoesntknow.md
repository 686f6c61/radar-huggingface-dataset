# reaperdoesntknow/reaperdoesntknow

## Resumen
`reaperdoesntknow/reaperdoesntknow` es un repositorio de Hugging Face publicado por el usuario independiente reaperdoesntknow (Roy C, Convergent Intelligence LLC), un investigador independiente de aprendizaje automatico y red-teamer de IA. El repositorio actua como tarjeta de presentacion de su linea de trabajo: modelos de lenguaje open-weight de escala pequena (por debajo de 2B parametros), destilados a partir de bases como Qwen3, Gemma y LFM2.5, con escaleras completas de cuantizacion GGUF orientadas a despliegue en el borde.

La model card no describe un modelo concreto con arquitectura, pesos o datos de entrenamiento propios, sino un perfil de autor y un indice de enlaces a otros repositorios del mismo perfil (Qwen3.5-0.8-Cyber-GGUF, TopologicalQwen y la coleccion DistilQwen) y a dos articulos depositados con DOI. No se declara pipeline, licencia, idiomas, numero de parametros ni longitud de contexto para este repositorio.

Su relevancia es limitada desde el punto de vista tecnico: el repositorio acumula 0 descargas y 2 likes, se creo el 3 de agosto de 2026 y se actualizo el 26 de diciembre de 2026. Quien necesite evaluar los modelos reales del autor deberia acudir a los repositorios enlazados en la model card, no a este.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card menciona cuantizacion GGUF para otros modelos del autor) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | no disponible |

Datos del repositorio: ID `reaperdoesntknow/reaperdoesntknow`, autor `reaperdoesntknow`, etiqueta `region:us`, 0 descargas, 2 likes, creado el 2026-08-03 y actualizado el 2026-12-26.

## Arquitectura y entrenamiento
No hay informacion disponible sobre arquitectura, numero de tokens de entrenamiento, composicion del dataset ni metodos de alineacion (RLHF, DPO u otros) para este repositorio. La model card no contiene ninguna descripcion tecnica del artefacto alojado.

El texto de la model card si describe la metodologia general del autor para sus otros modelos: pipelines de destilacion sobre bases Qwen3, Gemma y LFM2.5, una filosofia de trabajo denominada *structure over scale* orientada a extraer capacidad de modelos de menos de 2B parametros, arquitecturas de autoevaluacion con el esquema explorar, examinar y responder, y variantes de investigacion sin filtros de seguridad orientadas a red-teaming. Tambien menciona un marco matematico en fase de investigacion llamado Discrepancy Calculus. Ninguno de estos elementos se aplica de forma verificable al repositorio `reaperdoesntknow/reaperdoesntknow`, que carece de pesos y de documentacion propia.

## Capacidades
- No hay capacidades documentadas para este repositorio concreto.
- La model card no declara generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, soporte de agentes ni capacidades multilingues para este ID.
- El contenido de la tarjeta apunta a capacidades de otros modelos del autor: modelos pequenos cuantizados en GGUF para despliegue en el borde, destilacion a partir de bases Qwen3, Gemma y LFM2.5, y variantes sin filtros de seguridad para evaluacion adversarial.

## Casos de uso
- Evaluacion de la linea de trabajo del autor: este repositorio sirve como punto de entrada para localizar los modelos reales del perfil; un desarrollador interesado en modelos por debajo de 2B parametros puede revisar los enlaces de la model card antes de descargar nada.
- Seguimiento de investigacion open-weight: util para investigadores que quieran rastrear la produccion de un autor independiente mediante los DOI de sus articulos y la coleccion DistilQwen.
- Referencia para pipelines de cuantizacion GGUF: la model card menciona escaleras completas de cuantizacion y re-hospedaje por parte de terceros como mradermacher, lo que puede servir para localizar checkpoints ya cuantizados de otros modelos del mismo autor.
- Evaluacion de seguridad y red-teaming: el autor publica variantes de investigacion con filtros retirados, por lo que el perfil es relevante como fuente de artefactos para pruebas de modos de fallo, siempre con las cautelas de uso y licencia de cada repositorio enlazado.
- Analisis metodologico: los articulos *Structure Over Scale* y *Three Teachers to Dual Cognition* documentan el enfoque de destilacion del autor y son el material adecuado para entender su metodo, no este repositorio.
- No se recomienda como dependencia de produccion: sin pipeline, licencia, idiomas ni pesos declarados, el repositorio no aporta un artefacto ejecutable.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible, al no existir pesos ni especificacion de parametros para este repositorio.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponibles. La model card menciona GGUF y cuantizacion para modelos del autor, lo que en principio permitiria inferencia con llama.cpp, Ollama o motores compatibles con GGUF, pero no hay artefacto de este repositorio que confirmar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No disponible. El repositorio no contiene un modelo con parametros o contexto documentados que permita compararlo con alternativas de la misma categoria. Los modelos referenciados en la model card (Qwen3.5-0.8-Cyber-GGUF, TopologicalQwen, la coleccion DistilQwen) pertenecen al mismo autor y estan fuera del alcance de esta ficha.

## Limitaciones y advertencias
- Ausencia total de documentacion tecnica: no hay arquitectura, parametros, contexto, licencia ni idiomas declarados.
- Sin licencia declarada, no puede asumirse permiso de uso comercial ni de redistribucion.
- Sin pipeline declarado, no hay garantia de que el repositorio contenga un artefacto inferible.
- Metricas de adopcion practicamente nulas (0 descargas, 2 likes), lo que no aporta evidencia de uso o revision por terceros.
- La model card describe metodologia (destilacion, variantes sin filtros de seguridad, red-teaming), pero esa descripcion corresponde al perfil del autor y no debe atribuirse a este repositorio sin verificacion en los repositorios enlazados.
- La mencion a variantes de investigacion sin guardrails implica riesgos de contenido no filtrado si se usan modelos de la misma linea; requiere evaluacion propia antes de cualquier despliegue.
- Riesgo de confusion de nombres: el ID del repositorio coincide con el nombre del autor, por lo que puede tratarse de una tarjeta de perfil y no de un modelo.

## Enlaces
- Repositorio: https://huggingface.co/reaperdoesntknow/reaperdoesntknow
- Qwen3.5-0.8-Cyber-GGUF: https://huggingface.co/reaperdoesntknow/Qwen3.5-0.8-Cyber-GGUF
- TopologicalQwen: https://huggingface.co/reaperdoesntknow/TopologicalQwen
- Coleccion DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069ef1c
- Perfil de cuantizacion de terceros (mradermacher): https://huggingface.co/mradermacher
- Articulo *Structure Over Scale*: https://doi.org/10.57967/hf/8165
- Articulo *Three Teachers to Dual Cognition*: https://doi.org/10.57967/hf/8184
- Sitio del autor: https://convergentintel.com
