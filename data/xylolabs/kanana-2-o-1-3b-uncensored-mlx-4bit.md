# Xylolabs/kanana-2-o-1.3b-Uncensored-MLX-4bit

## Resumen
kanana-2-o-1.3b-Uncensored-MLX-4bit es una version cuantizada a 4 bits en formato MLX del modelo base kakaocorp/kanana-2-o-1.3b, publicada por el usuario Xylolabs en Hugging Face. Se trata de una variante "uncensored" del modelo original de Kakao Corp, orientada a generacion de texto y conversacion en coreano e ingles, con 1.3 millones de parametros segun su nomenclatura y distribuida como repositorio de 1.0 GB en safetensors para la libreria MLX.

El modelo resuelve el problema de ejecutar un LLM conversacional de forma local en hardware Apple Silicon, aprovechando el formato MLX y la cuantizacion a 4 bits para reducir el consumo de memoria. Su relevancia actual radica en que permite desplegar un modelo afinado/descensurado en Macs sin GPU dedicada, aunque con acceso restringido en Hugging Face (requiere aceptar condiciones) y bajo la licencia kanana-open-license.

La ficha se elabora unicamente con los metadatos publicados; no se dispone de model card detallada, datos de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | step3p5 (segun tag); detalles de capas no disponibles |
| Parametros totales | 1.3B (segun nomenclatura del ID; no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX) |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | kanana-open-license (tag license:other) |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento
Los metadatos indican el tag de arquitectura "step3p5" y el modelo base kakaocorp/kanana-2-o-1.3b. No se dispone de informacion publicada en la informacion proporcionada sobre el numero de capas, dimensiones de atencion, mecanismo de atencion, numero de tokens de entrenamiento, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La variante aqui descrita es una cuantizacion a 4 bits en MLX de ese modelo base, por lo que hereda la arquitectura del original sin cambios estructurales conocidos.

La etiqueta "uncensored" sugiere que el modelo ha sido modificado o reentrenado para reducir rechazos de contenido, pero no se documenta en la informacion disponible el metodo empleado (abliteration, fine-tuning con datasets sin filtro, etc.) ni el impacto sobre capacidades. Tampoco se confirma la existencia de decodificacion especulativa, atencion lineal u otras innovaciones tecnicas.

## Capacidades
- Generacion de texto conversacional en coreano e ingles.
- Capacidad de razonamiento y respuesta a instrucciones segun el pipeline text-generation declarado.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a ko y en segun los tags.
- Modo "thinking" o etiquetas think: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles (modelo solo de texto).

## Casos de uso
- Asistente conversacional local en macOS: el modelo puede ejecutarse con MLX en Apple Silicon para mantener conversaciones multi-turno sin conexion, gracias a su cuantizacion 4-bit y tamano reducido de 1.3B.
- Prototipado de chatbots en coreano: es adecuado para desarrolladores que necesitan un modelo ligero que responda en coreano e ingles en entornos de pruebas con recursos limitados.
- Generacion de texto sin restricciones de filtrado: la variante "uncensored" puede emplearse en investigacion sobre seguridad, sesgos y comportamiento de modelos sin rechazos, siempre que se cumpla la licencia.
- Evaluacion de cuantizacion: sirve como caso de estudio para medir la degradacion de calidad entre el modelo base y su version 4-bit MLX en tareas de generacion.
- Integracion en aplicaciones de escritorio para Mac: al usar MLX y safetensors, puede embeberse en apps nativas de Apple sin dependencias de CUDA.
- Educacion y experimentacion: adecuado para docentes y estudiantes que quieran inspeccionar el comportamiento de un LLM pequeno cuantizado en local.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma verificada. El repositorio ocupa 1.0 GB, lo que sugiere un consumo de memoria en el entorno de 1-2 GB en 4 bits, pero no se confirma en la informacion proporcionada.
- GPU recomendadas: hardware Apple Silicon con soporte MLX (serie M1/M2/M3/M4). No se documentan requisitos para GPU NVIDIA.
- Cabe en consumer GPU: no disponible; el formato MLX esta orientado a Apple Silicon, no a CUDA.
- Opciones de despliegue: libreria MLX (unica indicada). No se confirma soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs/kanana-2-o-1.3b-Uncensored-MLX-4bit | 1.3B (no verificado) | no disponible | kanana-open-license | gated en HF | Variante 4-bit MLX, uncensored |
| kakaocorp/kanana-2-o-1.3b (base) | 1.3B (segun ID) | no disponible | kanana-open-license | HF (modelo base) | Original sin cuantizar ni modificar |
| Otros modelos 1.3B comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos para comparar |

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser una variante "uncensored", es esperable una menor alineacion de seguridad, aunque no se documenta.
- Riesgo de alucinacion: no cuantificado; modelos de 1.3B suelen presentar mayor tasa de alucinacion que modelos de mayor tamano.
- Limitaciones de contexto o idioma: solo se declaran coreano e ingles; no se especifica la longitud de contexto, lo que impide evaluar su idoneidad para tareas de contexto largo.
- Restricciones de licencia: kanana-open-license (license:other); es necesario revisar los terminos antes de uso comercial. El acceso esta restringido (gated) y requiere aceptar condiciones en Hugging Face.
- Caveats para produccion: la cuantizacion 4-bit puede degradar la calidad respecto al modelo base; no hay benchmarks publicados que lo confirmen. El formato MLX limita el despliegue a entornos Apple. El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos o VRAM a partir de el.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
