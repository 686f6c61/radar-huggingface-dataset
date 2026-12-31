# Xylolabs/Raon-1-mini-Uncensored-GGUF

## Resumen

Raon-1-mini-Uncensored-GGUF es una cuantizacion en formato GGUF del modelo Raon-1-mini de KRAFTON, publicada por Xylolabs. Se trata de una variante "abliterated" y sin censura (uncensored) del modelo base, orientada a generacion de texto conversacional en coreano e ingles. El modelo emplea una arquitectura de mezcla de expertos (MoE) con aproximadamente 28.783 millones de parametros totales, segun los metadatos del Hub.

La publicacion ofrece pesos listos para llama.cpp y herramientas compatibles, con cuantizaciones generadas mediante imatrix, lo que facilita el despliegue en entornos locales y endpoints compatibles. Su relevancia actual radica en que permite ejecutar un modelo MoE de ~28.800 millones de parametros en hardware de consumo mediante cuantizacion agresiva, ofreciendo una alternativa sin filtros de contenido para aplicaciones de investigacion y generacion de texto.

El acceso al repositorio esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. El modelo se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformador (derivada de KRAFTON/Raon-1-mini) |
| Parametros totales | 28.783.231.402 (~28,8 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantizaciones GGUF generadas con imatrix (variantes concretas no disponibles) |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 161,9 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de KRAFTON/Raon-1-mini, una mezcla de expertos (MoE) con 28.783.231.402 parametros totales. Xylolabs ha aplicado un proceso de "abliteration" (eliminacion de direcciones de rechazo en los pesos) para producir la variante Uncensored, lo que reduce las negativas del modelo ante solicitudes sensibles. Las cuantizaciones GGUF se han generado utilizando imatrix (matrices de importancia) para preservar mejor la calidad en niveles bajos de precision.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base empleo RLHF, DPO u otras tecnicas de alineamiento. Tampoco se detallan innovaciones tecnicas especificas del modelo base ni del proceso de abliteration mas alla de la etiqueta.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Razonamiento y generacion de codigo (capacidades heredadas del modelo base, no verificadas en la informacion disponible).
- Soporte de conversaciones multi-turno (etiqueta "conversational").
- Modo sin censura: responde a solicitudes que modelos alineados rechazarian, gracias a la abliteration.
- Compatible con endpoints y con llama.cpp (etiqueta "endpoints_compatible").
- No se especifica soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Generacion de texto creativo sin filtros: el modelo puede producir narrativa, guiones o dialogos sin las restricciones habituales de modelos alineados, util en investigacion sobre alineamiento y libertad creativa.
- Investigacion sobre seguridad y alineamiento: comparar el comportamiento de la variante abliterated frente al modelo base KRAFTON/Raon-1-mini para estudiar el efecto de la eliminacion de direcciones de rechazo.
- Despliegue local en hardware de consumo: las cuantizaciones GGUF con imatrix permiten ejecutar un MoE de ~28,8 mil millones de parametros en GPU de consumo mediante llama.cpp u Ollama.
- Asistencia conversacional en coreano e ingles: el modelo soporta ambos idiomas y puede integrarse en aplicaciones de chat multi-turno para usuarios de esas lenguas.
- Generacion de codigo en entornos locales: al ejecutarse via llama.cpp, puede integrarse en editores o pipelines sin depender de APIs externas, siempre que el hardware lo permita.
- Experimentacion con endpoints compatibles: la etiqueta endpoints_compatible facilita su uso en servidores de inferencia estandarizados para prototipado rapido.
- Analisis de contenido sensible para moderacion: usar las respuestas sin filtro para estudiar que tipos de solicitudes generan contenido problematico y calibrar sistemas de moderacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Como referencia orientativa, un modelo MoE de ~28,8 mil millones de parametros en GGUF de 4 bits suele requerir del orden de 15-20 GB de VRAM, pero este dato no esta confirmado en la ficha.
- GPU recomendadas: no disponibles. El tamano del repo (161,9 GB) sugiere que incluye multiples cuantizaciones, algunas de alta precision que excederian GPUs de consumo.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; depende de la cuantizacion elegida.
- Opciones de despliegue: llama.cpp (etiqueta llama-cpp), Ollama y cualquier runtime compatible con GGUF; compatible con endpoints (etiqueta endpoints_compatible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Raon-1-mini-Uncensored-GGUF (Xylolabs) | ~28,8 mil millones (MoE) | no disponible | Apache 2.0 | Gated en Hugging Face |
| KRAFTON/Raon-1-mini (base) | ~28,8 mil millones (MoE) | no disponible | no disponible | no disponible |
| Otros MoE abliterated GGUF | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento con modelos similares en la informacion proporcionada.

## Limitaciones y advertencias

- La variante es "abliterated" y sin censura: puede generar contenido ofensivo, ilegal o danino; no es apta para produccion sin moderacion adicional.
- Riesgo de alucinacion: no se dispone de evaluaciones de fidelidad del modelo base ni de la variante cuantizada.
- Idiomas limitados a coreano e ingles; no hay soporte documentado de espanol.
- Longitud de contexto no disponible, lo que impide evaluar su idoneidad para tareas de contexto largo.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar.
- La cuantizacion GGUF puede introducir degradacion de calidad adicional respecto al modelo base, especialmente en niveles bajos de bits.
- Licencia Apache 2.0: permite uso comercial, pero el contenido generado sin filtros puede suponer responsabilidades legales para el desplegador.
- Los metadatos indican parametros activos no disponibles, por lo que no se puede estimar el coste computacional real por token.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Raon-1-mini-Uncensored-GGUF
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
