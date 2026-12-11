# richardyoung/gemma-4-31B-it-DiM-heretic-GGUF

## Resumen

`richardyoung/gemma-4-31B-it-DiM-heretic-GGUF` es una cuantizacion en formato GGUF del modelo `richardyoung/gemma-4-31B-it-DiM-heretic`, un derivado de la familia Gemma 4 de Google con tecnicas de "abliteration" y "heretic" aplicadas para reducir los rechazos en las respuestas. El autor, richardyoung, publica esta version optimizada para inferencia local en llama.cpp y Ollama mediante cuantizacion con matriz de importancia (imatrix).

El modelo cuenta con aproximadamente 30.700 millones de parametros (30,697,345,596 segun los pesos en safetensors del modelo base) y esta disenado para generacion de texto conversacional en ingles. La relevancia de esta ficha radica en que combina un modelo de gran tamano con una licencia permisiva (Apache 2.0) y pesos cuantizados listos para desplegar en hardware de consumo, si bien el acceso esta restringido en Hugging Face y requiere aceptar condiciones.

Es importante senalar que no se dispone de informacion verificable sobre la arquitectura interna, los datos de entrenamiento o los benchmarks del modelo base, por lo que muchos campos tecnicos se marcan como "no disponible". La ficha se limita a los datos confirmados en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de la familia Gemma 4) |
| Parametros totales | 30.697.345.596 (~30,7 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix (variantes concretas no especificadas) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (modelo base en safetensors) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la documentacion proporcionada. Por la nomenclatura y el tamano (30,7 B de parametros), se trata de un transformer derivado de la familia Gemma 4 de Google, al que se le han aplicado tecnicas de "abliteration" (modificacion de pesos para eliminar direcciones de rechazo) y el proceso denominado "heretic", orientado a reducir la censura del modelo. El prefijo "DiM" en el nombre no esta documentado en la informacion disponible.

Respecto al entrenamiento, no se han publicado detalles sobre el numero de tokens, la composicion del dataset ni el uso de RLHF o DPO. La cuantizacion se ha realizado con matriz de importancia (imatrix), una tecnica que pondera la precision de cada capa segun su relevancia para la perplejidad, lo que suele mejorar la calidad de las cuantizaciones de baja precision frente a metodos uniformes.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento de un solo turno y multi-turno (pipeline text-generation, tag conversational).
- Reduccion de rechazos gracias a las tecnicas heretic/abliterated aplicadas al modelo base.
- Compatible con endpoints (tag endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun los tags.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Generacion de texto creativo sin restricciones tematicas: el proceso heretic reduce los rechazos, lo que resulta util en escritura de ficcion o guiones donde el modelo base tenderia a declinar.
- Prototipado de asistentes conversacionales en local: al estar en GGUF, se puede ejecutar con llama.cpp u Ollama en una estacion de trabajo sin depender de la nube.
- Investigacion sobre alineacion y censura: permite comparar el comportamiento del modelo abliterated frente al original para estudiar el efecto de estas tecnicas en las respuestas.
- Despliegue en entornos con requisitos de privacidad: la inferencia local evita enviar datos a servicios externos, adecuado para experimentacion con datos sensibles.
- Evaluacion de cuantizaciones imatrix: sirve como caso de estudio para medir la perdida de calidad entre variantes GGUF de distinta precision.
- Generacion de contenido en ingles para pipelines de datos: integrable como generador de texto en procesos batch mediante llama.cpp.
- Base para fine-tuning posterior: al ser Apache 2.0, puede servir de punto de partida para ajustes especificos, aunque el acceso restringido condiciona su uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: para 30,7 B de parametros, una cuantizacion Q4_K_M requiere aproximadamente 18-20 GB, Q5_K_M unos 22-24 GB y Q8_0 alrededor de 33-35 GB (estimaciones orientativas; las variantes exactas no estan documentadas).
- GPU recomendadas: A100 40/80 GB, H100, o dos RTX 4090 en configuracion multi-GPU para cuantizaciones altas.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con cuantizaciones Q4 o Q5; en GPUs de 16 GB solo con cuantizaciones muy agresivas (Q2/Q3) con perdida notable de calidad.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el tag endpoints_compatible sugiere soporte en plataformas de inferencia gestionada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| richardyoung/gemma-4-31B-it-DiM-heretic-GGUF | ~30,7 B | no disponible | apache-2.0 | GGUF, acceso restringido |
| Gemma 4 31B IT (original) | ~30,7 B | no disponible | licencia Gemma (terminos propios) | safetensors, acceso abierto |
| Alternativas abliterated de 30B | no disponible | no disponible | variable | no disponible |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face antes de descargar.
- Solo ingles: los tags indican soporte unicamente en `en`.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de este tamano; no hay evaluaciones publicadas que lo cuantifiquen.
- Sesgos: al ser un derivado de Gemma sin documentacion de alineacion adicional, puede heredar sesgos del modelo base; las tecnicas heretic pueden amplificar respuestas no filtradas.
- La abliteration elimina direcciones de rechazo, lo que puede producir contenido inapropiado o inseguro en produccion; no recomendado para aplicaciones orientadas al usuario sin capas adicionales de moderacion.
- Licencia Apache 2.0 declarada por el autor, pero el modelo base Gemma tiene sus propios terminos; conviene verificar la compatibilidad antes de uso comercial.
- Sin datos de contexto maximo ni de benchmarks: dificil de evaluar para tareas que requieran ventanas largas.
- Cuantizacion GGUF: introduce perdida de precision respecto al modelo en safetensors.

## Enlaces

- Hugging Face: https://huggingface.co/richardyoung/gemma-4-31B-it-DiM-heretic-GGUF
- Modelo base: https://huggingface.co/richardyoung/gemma-4-31B-it-DiM-heretic
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
