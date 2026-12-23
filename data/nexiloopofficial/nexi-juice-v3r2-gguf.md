# nexiloopofficial/nexi-juice-v3r2-GGUF

## Resumen

NEXI Juice v3r2 (2B) es un modelo de generacion de diseno web desarrollado por nexiloopofficial, disenado para producir paginas HTML completas y autocontenidas a partir de un brief de una linea. Se distribuye en formato GGUF Q4_K_M y esta pensado para inferencia en CPU, con un requisito de memoria de aproximadamente 2-3 GB de RAM, lo que lo situa como la opcion de gama mas baja de la linea NEXI Juice.

El modelo es un instruct de 2B parametros afinado con LoRA (denominado "round-2 champion" en la model card) y cuenta con 1.881.825.088 parametros totales segun los metadatos del Hub. Su relevancia actual es limitada: la propia model card lo marca como superseded por nexi-juice-v4-GGUF (4B) y nexi-juice-v5-8b-GGUF (8B), y se mantiene publico unicamente como opcion para entornos de recursos extremadamente bajos.

La licencia es Apache-2.0 y el modelo no es un chatbot generalista, sino una herramienta especializada en generacion de diseno (JSON de especificacion de diseno + pagina HTML completa).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (instruct, afinado con LoRA); detalles de arquitectura base no disponibles |
| Parametros totales | 1.881.825.088 (~2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (segun el ejemplo de uso con `n_ctx=8192`) |
| Tipos de cuantizacion | GGUF Q4_K_M (unica variante indicada) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

La model card describe el modelo como un instruct de 2B parametros afinado con LoRA, identificado como "round-2 champion" de la linea de diseno de NEXI. No se proporcionan detalles sobre la arquitectura base (familia del transformer, atencion, tokenizador) ni sobre el dataset de entrenamiento (numero de tokens, composicion, uso de RLHF/DPO).

El dato tecnico mas relevante es que la model card documenta que el modelo alcanzo su techo de capacidad: no pudo absorber mas datos de entrenamiento sin regresion, lo que motivo el salto de la linea a modelos de 4B y 8B. Esta limitacion esta documentada en el informe de design-lab enlazado en la model card.

## Capacidades

- Generacion de paginas HTML completas y autocontenidas a partir de un brief de una linea, sin activos externos.
- Generacion de una especificacion de direccion de diseno en JSON antes de construir la pagina.
- Generacion de codigo HTML/CSS para diseno web.
- Inferencia en CPU con llama.cpp (etiqueta `cpu-inference`).
- Compatible con endpoints (etiqueta `endpoints_compatible`).
- Modo conversacional basico (etiqueta `conversational`), aunque la model card indica explicitamente que es un modelo de generacion de diseno, no un modelo de chat.
- No se documentan capacidades de tool calling, agentes, vision, audio, matematicas ni razonamiento multi-paso.

## Casos de uso

- Prototipado rapido de landing pages: el modelo recibe un brief de una linea (por ejemplo, "A landing page for a bakery") y devuelve una especificacion JSON mas una pagina HTML completa, util para generar borradores iniciales en entornos sin GPU.
- Generacion de mockups offline en equipos de bajos recursos: al requerir solo 2-3 GB de RAM en Q4_K_M, puede ejecutarse en portatiles antiguos o contenedores sin GPU para producir paginas HTML de demostracion.
- Automatizacion de plantillas HTML en pipelines ligeros: integrable via llama.cpp en scripts que generen paginas estaticas a partir de descripciones textuales, sin dependencias de servicios en la nube.
- Educacion y experimentacion con modelos pequenos: sirve como ejemplo practico de un modelo especializado de 2B en GGUF para estudiar tecnicas de generacion de codigo HTML y evaluacion por rubrica.
- Generacion de paginas de relleno para pruebas de front-end: util para crear contenido HTML variado en tests de renderizado o de accesibilidad sin salir del entorno local.
- Evaluacion comparativa de lineas de modelos: al compartir harness con v4 y v5 (rubrica sobre 10 briefs retenidos), permite reproducir la comparativa de rendimiento entre tamanos dentro de la misma familia.

## Benchmarks y rendimiento

La model card reporta resultados medidos con el mismo harness que v4 y v5 (10 briefs retenidos, temperatura 0.7):

| Metrica | NEXI Juice v3r2 (2B) | Referencia 4B (champion) |
|---|---|---|
| Rubric avg | 87.4 | 88-89 |
| Floor | 66.5 | 79.8 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: ~2-3 GB de RAM en cuantizacion Q4_K_M (inferencia en CPU).
- GPU recomendadas: no se especifican; el modelo esta orientado a CPU. Cualquier GPU consumer con >=4 GB de VRAM podria ejecutarlo, pero no hay datos oficiales.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna, aunque el caso de uso declarado es CPU.
- Opciones de despliegue: llama.cpp (ejemplo oficial con `llama_cpp.Llama`), y por formato GGUF es compatible con el ecosistema llama.cpp (Ollama, servidores compatibles con GGUF); no se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (rubric avg / floor) | Licencia | Estado |
|---|---|---|---|---|---|
| NEXI Juice v3r2 (2B) | ~2B | 8192 | 87.4 / 66.5 | Apache-2.0 | Superseded |
| NEXI Juice v4 (4B) | 4B | No disponible | 88-89 / 79.8 | No disponible en la info | Activo |
| NEXI Juice v5 (8B) | 8B | No disponible | No disponible | No disponible en la info | Flagship |

No se dispone de datos de modelos comparables de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Repeticion de copy dentro de las paginas generadas.
- Diversidad de paletas menor que en v4 y v5.
- Floor mas bajo que los modelos de 4B y 8B: las peores paginas son notablemente mas debiles (66.5 frente a 79.8).
- Modelo de generacion de diseno unicamente; no es un modelo de chat generalista.
- Alcanzo su techo de capacidad durante el entrenamiento; no admite mas datos sin regresion.
- No se documentan sesgos conocidos ni riesgos de alucinacion especificos, pero al ser un modelo de generacion de codigo HTML puede producir marcado invalido o contenido no solicitado.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- Modelo marcado como superseded: para produccion se recomienda evaluar v4 o v5.
- Descargas y likes en el Hub: 0 en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/nexiloopofficial/nexi-juice-v3r2-GGUF
- Modelo sucesor v4: https://huggingface.co/nexiloopofficial/nexi-juice-v4-GGUF
- Modelo sucesor v5: https://huggingface.co/nexiloopofficial/nexi-juice-v5-8b-GGUF
- Informe design-lab: https://github.com/PupppyLoverr/NEXI-Models-Drivers/blob/main/docs/design-lab/V4_REPORT.md
