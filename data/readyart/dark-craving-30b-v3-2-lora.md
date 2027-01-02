# ReadyArt/Dark-Craving-30B-v3.2-LoRA

## Resumen

Dark-Craving-30B-v3.2-LoRA es un adaptador LoRA publicado por el usuario ReadyArt sobre el modelo base meta-models/Muse-Glimmer-1.5-30B, orientado a generacion de texto conversacional con enfasis en roleplay y contenido para adultos (etiquetado como NSFW y explicit). El repositorio contiene unicamente los pesos del adaptador en formato safetensors (3,4 GB), no el modelo completo, por lo que su uso requiere cargar el modelo base y aplicar el LoRA.

El modelo se presenta como "unaligned", es decir, sin las capas habituales de rechazo o moderacion conversacional, y esta afinado para respuestas instructivas y multi-turno en ingles. Su relevancia practica es limitada fuera de nichos de roleplay y ERP (erotic roleplay); para desarrolladores e investigadores su interes principal reside en estudiar tecnicas de fine-tuning con LoRA sobre un base de 30B y el comportamiento de modelos sin alineacion.

No se dispone de informacion sobre arquitectura interna, longitud de contexto ni datos de entrenamiento del adaptador. El repo tiene 0 descargas y 1 like en el momento de la consulta, lo que indica que es una publicacion reciente y sin validacion comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer; arquitectura del base no disponible |
| Parametros totales | 30B en el modelo base (segun el nombre); parametros del adaptador no disponibles |
| Parametros activos | no disponible (no se indica que el base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato de pesos safetensors; cuantizacion GGUF/4-bit no documentada) |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (`base_model_relation: adapter`) que debe combinarse con el modelo base meta-models/Muse-Glimmer-1.5-30B. No se especifican el rango del LoRA, los modulos objetivo, el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF, DPO u otras. Tampoco se indica si el modelo base emplea atencion estandar o alguna variante (sliding window, attention lineal) ni su ventana de contexto.

La model card es fundamentalmente una plantilla estilizada de Markdown/CSS con avisos y etiquetas (nsfw, explicit, roleplay, unaligned, ERP, adult-content, mature, conversational, instruct), y no documenta detalles tecnicos verificables del proceso de entrenamiento. No hay informacion sobre la longitud de contexto nativa ni sobre innovaciones tecnicas como decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a tutoriales de roleplay.
- Capacidad instructiva: responde a instrucciones en formato de chat.
- Roleplay y ERP (erotic roleplay) con contenido explicito y para adultos.
- Modo "unaligned": sin las restricciones de rechazo tipicas de modelos alineados.
- Conversaciones multi-turno (longitud real de contexto no disponible).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso ni vision.
- No se documentan capacidades multilingues fuera del ingles.

## Casos de uso

- Roleplay conversacional en entornos de ficcion interactiva: el adaptador esta afinado para mantener personajes y tono narrativo consistente en intercambios multi-turno, con contenido explicito cuando el usuario lo solicita.
- Estudio de fine-tuning con LoRA: investigadores pueden inspeccionar el adaptador como ejemplo de training de bajo rango sobre un base de 30B y comparar el efecto en el comportamiento frente al base.
- Evaluacion de modelos sin alineacion: util como caso de estudio para medir tasas de rechazo, sesgos y seguridad en modelos "unaligned" frente a contrapartidas alineadas.
- Prototipos de Experience RP (ERP) para aplicaciones para adultos: integrable en backends de chat donde el contenido explicito es un requisito de producto y existen controles de edad y consentimiento externos.
- Generacion creativa de ficcion de genero: redaccion asistida de narrativa oscura o romantica en ingles, aprovechando el vocabulario afinado del adaptador.
- Investigacion en moderacion de contenido: utilizado como generador adversario para construir datasets de deteccion de contenido NSFW/ERP y entrenar clasificadores de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion; como referencia, el base tienen 30B parametros, lo que requiere aproximadamente 60 GB en fp16, ~30 GB en int8 y ~18-20 GB en 4-bit. El adaptador LoRA anade pocos GB al cargarse.
- GPU recomendadas (estimacion por tamano del base, no confirmada): A100 80 GB para fp16; H100 80 GB; 2x RTX 4090 para fp16, o una RTX 4090 en cuantizacion 4-bit.
- ¿Cabe en consumer GPU?: probablemente en RTX 4090 (24 GB) solo en 4-bit; en GPUs de 12-16 GB no es viable con este tamano.
- Opciones de despliegue: no documentadas; tecnicamente seria via vLLM, TGI o llama.cpp cargando el base y aplicando el adaptador (merge de LoRA) — no confirmado por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ReadyArt/Dark-Craving-30B-v3.2-LoRA | Base 30B (LoRA) | no disponible | sin benchmarks | apache-2.0 | HF (0 descargas) |
| meta-models/Muse-Glimmer-1.5-30B (base) | 30B | no disponible | no disponible | no disponible | HF |
| Alternativas de roleplay 30B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la informacion proporcionada; la comparativa se limita al modelo base.

## Limitaciones y advertencias

- Contenido para adultos: el modelo esta etiquetado como NSFW, explicit y not-for-all-audiences; no debe desplegarse sin controles de edad y consentimiento.
- Modelo "unaligned": no incorpora capas de rechazo, por lo que puede generar contenido sensible sin filtros; no apto para aplicaciones de cara al publico sin moderacion adicional.
- Riesgo de alucinacion: no se documenta, pero al ser un modelo conversacional sin mecanismos de verificacion, el riesgo es alto para usos factuales.
- Idioma limitado al ingles: no se garantiza calidad en castellano ni en otros idiomas.
- Longitud de contexto desconocida: puede truncar conversaciones largas sin aviso documentado.
- Licencia apache-2.0 declarada en el repositorio, pero el modelo base tiene su propia licencia que no se especifica; es necesario verificar la licencia del base antes de cualquier uso comercial.
- Datos de entrenamiento no publicados: no se puede auditar la composicion del dataset ni la procedencia de los datos.
- Repositorio sin validacion comunitaria: 0 descargas y 1 like, por lo que no existe evidencia externa de calidad o estabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/ReadyArt/Dark-Craving-30B-v3.2-LoRA
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B (referenciado en la model card; no verificado)
