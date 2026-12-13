# Tohirju/sl-scarp

## Resumen

Tohirju/sl-scarp es un modelo de lenguaje conversacional publicado en Hugging Face por el usuario Tohirju. El repositorio contiene pesos en formato GGUF, lo que indica que esta pensado para inferencia con llama.cpp u otras herramientas compatibles con este formato, y esta etiquetado como "endpoints_compatible", lo que sugiere que puede desplegarse en infraestructuras de inferencia gestionadas que aceptan este tipo de artefactos.

El dato mas relevante es su tamano: 8.953.803.264 parametros segun los metadatos de safetensors, es decir, aproximadamente 8,95 mil millones de parametros. Esto lo situa en la franja de los modelos de clase 8B-9B, un rango muy popular para despliegue en GPU de consumo y en entornos de produccion con requisitos moderados de VRAM.

La informacion publica disponible es muy limitada: no se especifica la arquitectura concreta, ni la longitud de contexto, ni los idiomas soportados, ni los datos de entrenamiento. El acceso esta restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de descargar los pesos, y la licencia figura como "other", lo que obliga a revisar los terminos especificos antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene pesos GGUF; se desconoce que niveles) |
| Idiomas soportados | no disponible |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | GGUF (repo de 13,0 GB) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo en los metadatos disponibles. El unico dato estructural fiable es el numero de parametros (aproximadamente 8,95 mil millones) y el hecho de que los pesos distribuidos estan en formato GGUF, orientado a inferencia cuantizada. No se especifica si se trata de un transformer denso, un modelo con atencion lineal, una mezcla de expertos o una arquitectura hibrida.

Tampoco hay datos sobre el corpus de entrenamiento: se desconoce el numero de tokens utilizados, la composicion del dataset, si hubo fases de ajuste supervisado, RLHF o DPO, ni si se aplicaron tecnicas como decodificacion especulativa o destilacion. Cualquier afirmacion sobre el proceso de entrenamiento seria especulativa y no debe asumirse.

## Capacidades

- Generacion de texto conversacional: la etiqueta "conversational" del repositorio indica que el modelo esta orientado a dialogos multi-turno.
- Compatibilidad con endpoints de inferencia: la etiqueta "endpoints_compatible" sugiere integracion con plataformas de despliegue gestionado.
- Capacidades de razonamiento, codigo o matematicas: no documentadas.
- Soporte de tool calling o function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas; no se listan idiomas.
- Capacidades especiales (modo thinking, vision, audio): no documentadas.

## Casos de uso

- Prototipado de asistentes conversacionales: al estar en formato GGUF y tener ~8,95B de parametros, puede ejecutarse en estaciones de trabajo con GPU de consumo para validar flujos de chat multi-turno antes de invertir en modelos mayores.
- Despliegue en local con llama.cpp u Ollama: el formato GGUF permite servir el modelo en entornos sin acceso a la nube, util para pruebas de privacidad o entornos air-gapped, siempre que se acepten las condiciones de acceso.
- Evaluacion comparativa interna: sirve como candidato de referencia en la franja 8B-9B para comparar latencia y calidad frente a otros modelos del mismo tamano en tareas de generacion de texto.
- Integracion en pipelines de inferencia gestionada: la etiqueta endpoints_compatible facilita probar el modelo en plataformas que aceptan artefactos GGUF sin escribir codigo de servidor propio.
- Experimentacion academica con modelos de acceso restringido: util para estudiar el comportamiento de modelos de ~9B en tareas de dialogo, asumiendo que se cumplan los terminos de la licencia "other".
- Base para ajuste fino posterior: al disponer de pesos de ~8,95B, puede servir como punto de partida para tareas especificas, aunque la licencia debe revisarse antes de redistribuir derivados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~8,95B de parametros, en cuantizacion de 8 bits se necesitan aproximadamente 9-10 GB de VRAM; en 4 bits, alrededor de 5-6 GB; en FP16, en torno a 18 GB.
- GPU recomendadas: para FP16, una A100 40 GB, H100 o RTX 4090 (24 GB) son adecuadas; para cuantizaciones de 4-8 bits, una RTX 3090, RTX 4070 Ti o RTX 4080 resultan suficientes.
- Cabe en GPU de consumo: si, en cuantizaciones de 4 y 8 bits cabe en tarjetas con 8-12 GB de VRAM o mas, como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4070.
- Opciones de despliegue: llama.cpp y Ollama por el formato GGUF; tambien servidores compatibles con endpoints que acepten GGUF. vLLM y TGI no estan confirmados para este artefacto concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Tohirju/sl-scarp | ~8,95B | no disponible | other (gated) | GGUF | Acceso restringido |
| Llama 3.1 8B | 8B | 128K | Llama 3.1 Community License | safetensors, GGUF | Publico |
| Mistral 7B | 7,3B | 32K | Apache 2.0 | safetensors, GGUF | Publico |
| Qwen2.5 7B | 7,6B | 128K | Apache 2.0 (mayoria de variantes) | safetensors, GGUF | Publico |

La comparativa se limita a parametros, contexto y licencia, ya que no hay datos de rendimiento publicados para sl-scarp. Frente a las alternativas citadas, la diferencia principal es el acceso restringido y la ausencia de documentacion tecnica, lo que complica su adopcion en produccion frente a modelos con licencias permisivas y especificaciones publicas.

## Limitaciones y advertencias

- Ausencia total de documentacion tecnica: no se conocen arquitectura, contexto, datos de entrenamiento ni idiomas, lo que impide evaluar su idoneidad con rigor.
- Licencia "other": es imprescindible leer los terminos asociados al acceso restringido antes de cualquier uso comercial o redistribucion.
- Acceso gated: requiere aceptar condiciones en Hugging Face, lo que puede limitar la automatizacion de descargas en CI/CD.
- Riesgo de alucinacion: sin benchmarks ni model card detallada, no hay evidencia sobre la fiabilidad factual del modelo.
- Sesgos desconocidos: al no documentarse el corpus de entrenamiento, no es posible anticipar sesgos de genero, idioma o dominio.
- Soporte idiomatico incierto: no se listan idiomas, por lo que el rendimiento en castellano no esta garantizado.
- Sin garantias de mantenimiento: el repositorio no presenta descargas ni likes, lo que sugiere una adopcion muy baja y un riesgo elevado de falta de soporte.
- No recomendado para produccion critica sin una evaluacion previa exhaustiva por parte del equipo integrador.

## Enlaces

- Hugging Face: https://huggingface.co/Tohirju/sl-scarp
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
