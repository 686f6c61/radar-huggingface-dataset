# nexiloopofficial/nexi-juice-v4-GGUF

## Resumen

NEXI Juice v4r4 (4B) es un modelo de lenguaje especializado en generacion de diseno web, desarrollado por nexiloopofficial como parte de la linea abierta NEXI de modelos orientados a diseno. Se trata de un fine-tune LoRA de rango 16 sobre Qwen3-4B-Instruct-2507, una arquitectura transformer densa decoder-only de 4.022 millones de parametros, entrenado sobre datos de diseno validados en navegador y fusionado en cuatro rondas de refinamiento.

El modelo resuelve un problema concreto: generar paginas HTML completas, autocontenidas y con diseno profesional a partir de un brief de una linea, ejecutandose integramente en CPU y de forma offline. Su relevancia radica en que, segun las mediciones del autor, iguala en calidad media (rubrica 89,1) al flagship v5 de 8B con la mitad de tamano (2,4 GB frente a 5,0 GB), lo que lo convierte en una opcion practica para entornos con RAM o disco limitados.

Se distribuye unicamente como GGUF cuantizado Q4_K_M, con un contexto de 8192 tokens configurado en el ejemplo de uso, licencia Apache-2.0 heredada del modelo base y compatibilidad con llama.cpp y endpoints de tipo OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only (Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 (~4B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8192 tokens (segun ejemplo de uso; contexto nativo de Qwen3-4B no disponible en la informacion) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso decoder-only de 4.022 millones de parametros. Sobre esa base se aplico un fine-tune LoRA de rango 16 entrenado con datos de diseno validados en navegador, posteriormente fusionado en los pesos y sometido a cuatro rondas de refinamiento. La seleccion del checkpoint final (ck300) es empirica: el autor documenta un "acantilado de sobreajuste" medido, de modo que checkpoints posteriores no necesariamente rinden mejor.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. La innovacion destacable no es arquitectonica sino de producto: el modelo produce como salida una especificacion de diseno en JSON seguida de un documento HTML completo y autocontenido (CSS inline, sin recursos externos), con secciones multiples, diseno responsive y copy real. El flujo de inferencia esta pensado para CPU (8 hilos, ~11,9 tok/s de decodificacion y 66 tok/s de ingesta de prompt medidos en un x86 de 8 nucleos).

## Capacidades

- Generacion de paginas HTML completas y autocontenidas a partir de un brief de una linea.
- Produccion de una especificacion de diseno en JSON antes del HTML, como paso intermedio estructurado.
- Diseno responsive con CSS inline y multiples secciones, sin dependencias externas.
- Generacion de copy real integrado en la pagina.
- Inferencia en CPU y completamente offline mediante llama.cpp.
- Compatibilidad con endpoints de tipo OpenAI (tag `endpoints_compatible`).
- Generacion conversacional basica (tag `conversational`), aunque el modelo esta orientado a diseno y no a chat general.
- No disponible: tool calling, function calling, agentes, razonamiento multi-paso, vision, audio, modo thinking o capacidades multilingues documentadas.

## Casos de uso

- Prototipado rapido de landing pages: a partir de un brief de una linea, el modelo devuelve una especificacion JSON y un HTML completo que puede previsualizarse directamente en el navegador, ideal para validar direcciones de diseno antes de invertir en desarrollo.
- Generacion de plantillas para estudios creativos y pequenos negocios: el modelo produce paginas con copy real y secciones multiples, adecuado para entregar borradores funcionales a clientes sin infraestructura de servidor.
- Herramientas de diseno offline para entornos sin conectividad: al ejecutarse en CPU con llama.cpp, puede integrarse en aplicaciones de escritorio o portatiles que generen paginas sin depender de APIs externas.
- Automatizacion de variantes de diseno: ejecutando el modelo con distintas semillas y briefs se pueden generar multiples propuestas de una misma pagina para comparacion A/B o seleccion editorial.
- Educacion y formacion en desarrollo web: el modelo sirve para ilustrar estructuras HTML, sistemas de diseno en JSON y tecnicas de CSS inline en un entorno local y reproducible.
- Pipelines de generacion de documentacion o paginas estaticas: el HTML autocontenido puede volcarse directamente a un directorio de build o a un generador de sitios estaticos sin pasos de ensamblaje adicionales.
- Evaluacion comparativa de modelos de diseno: al compartir linea con el flagship v5 de 8B, permite reproducir las pruebas del autor (rubrica, contraste WCAG, bucles de copy) en hardware modesto.

## Benchmarks y rendimiento

El autor publica resultados propios (no benchmarks estandar como MMLU o HumanEval) en una comparativa head-to-head frente al flagship v5 de 8B, con 2 semillas x 10 briefs retenidos por modelo, replicada en dos maquinas:

| Metrica | NEXI Juice v4r4 (4B) | v5 ck225 (8B) |
|---|---|---|
| Media de rubrica | 89,1 | 89,1 (empate) |
| Tasa de aprobado de contraste (WCAG renderizado) | 85,5 % | 90,6 % |
| Peor contraste por pagina | 29 % | 60 % |
| Paginas con violaciones de bucle de copy | 8/20 | 4/20 |

Frente a su base sin entrenar (Qwen3-4B): rubrica 88-89 frente a 60,1; suelo (floor) 79,8 frente a 0,6; cero colapsos degenerados frente a colapsos frecuentes.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~3,5-4,5 GB en Q4_K_M (tamano de fichero ~2,4 GB).
- GPU recomendadas: no disponible; el modelo esta optimizado para CPU y no se documentan requisitos de GPU.
- Cabe en GPU consumer: no disponible (no se especifica); por tamano, cualquier GPU con 6 GB o mas de VRAM podria alojar la cuantizacion Q4_K_M, pero el autor no lo confirma.
- Opciones de despliegue: llama.cpp (ejemplo oficial con `llama_cpp.Llama`, `n_ctx=8192`, `n_threads=8`); compatible con endpoints de tipo OpenAI segun los tags del Hub. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput medidos: ~11,9 tok/s de decodificacion y 66 tok/s de ingesta de prompt en CPU x86 de 8 nucleos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (rubrica del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NEXI Juice v4r4 (4B) | 4B | 8192 (configurado) | 89,1 | Apache-2.0 | GGUF Q4_K_M en Hugging Face |
| NEXI v5 ck225 (8B) | 8B | No disponible | 89,1 | No disponible | No disponible en la informacion |
| Qwen3-4B-Instruct-2507 (base) | 4B | No disponible | 60,1 | Apache-2.0 | Disponible en Hugging Face |

El v4r4 iguala la calidad media del v5 de 8B con la mitad de tamano, aunque el 8B es mas robusto (menos paginas catastroficas y menos bucles de copy). Frente a su base Qwen3-4B, el fine-tune supone una mejora medida muy amplia en la tarea de diseno, pero el modelo pierde proposito generalista.

## Limitaciones y advertencias

- Repeticion de copy dentro de las paginas: es la principal debilidad segun el autor (8 de 20 paginas con violaciones de bucle de copy).
- Paginas oscuras con contraste catastrofico ocasional: el peor caso medido baja al 29 % de aprobado WCAG.
- Modelo especializado en diseno: no es un modelo de chat general y su uso fuera de generacion de paginas no esta validado.
- Idiomas soportados no documentados: el autor no publica la lista de idiomas; el ejemplo de uso esta en ingles.
- Riesgo de alucinacion en copy y contenido: al generar texto real para paginas, puede inventar datos, nombres o afirmaciones sin base.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se hereda del modelo base Qwen3-4B; conviene revisar los terminos del modelo base.
- Seleccion de checkpoint sensible: el autor advierte de un acantilado de sobreajuste, por lo que versiones posteriores del checkpoint pueden degradar el rendimiento.
- Sin datos de benchmarks estandar ni evaluaciones independientes: todas las metricas provienen del autor del modelo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario inexistentes.

## Enlaces

- Hugging Face: https://huggingface.co/nexiloopofficial/nexi-juice-v4-GGUF
- Informe tecnico V4 (repositorio del autor): https://github.com/PupppyLoverr/NEXI-Models-Drivers/blob/main/docs/design-lab/V4_REPORT.md
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
