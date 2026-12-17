# Ravenqh/rf-ads-surrogate

## Resumen

PixelPA (identificado en el repositorio como `Ravenqh/rf-ads-surrogate`) es un conjunto de modelos sustitutos (*surrogate models*) basados en redes neuronales PyTorch para el diseno inverso y la evaluacion rapida de amplificadores de potencia (PA) de radiofrecuencia y redes de adaptacion microstrip pixeladas. Lo desarrolla el autor Ravenqh (repositorio fuente `Raven49963/pixelpa`) y su proposito es sustituir, en la fase de exploracion, las costosas simulaciones electromagneticas y de balance armonico en ADS por predicciones instantaneas de parametros S y curvas de eficiencia.

La version estable documentada es V12, que evalua pares de redes de adaptacion de 8x8 pixeles para el transistor CG2H40010F a 29 dBm en seis frecuencias entre 2,20 y 2,70 GHz, combinando tres modelos pasivos C5 y cinco modelos activos PA v4. La version mas reciente, V14.4.0, sustituye el conjunto pasivo C5 por tres redes LC aprendidas, conserva los cinco modelos activos v4 y anade correcciones puras e hibridas; segun la model card, la correccion hibrida reduce el MAE de S11 en el peor caso de banda de 0,371 dB a 0,166 dB sobre 56 holdouts historicos.

No es un modelo de lenguaje: es un modelo numerico de dominio especifico para ingenieria de RF. Su relevancia radica en que permite filtrar miles de candidatos de layout en segundos y reservar las simulaciones completas de ADS para un subconjunto corto de finalistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales PyTorch (ensembles de miembros); la variante C4 usa una arquitectura compacta de 1.618.917 parametros por miembro con inferencia por media compleja. Arquitectura interna detallada no disponible |
| Parametros totales | 1.618.917 por miembro en C4; el resto de checkpoints no especifica conteo |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo numerico, no secuencial) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (documentacion); el modelo opera sobre tensores numericos, no texto |
| Licencia | Apache-2.0 |
| Formato de pesos | Checkpoints PyTorch (`.pt`) |

## Arquitectura y entrenamiento

Los modelos pasivos se entrenaron con datos simulados en ADS Momentum para mascaras de cobre de 8x8 pixeles sobre sustrato RO4350B nominal de 20 mil (permitividad relativa 3,66), con pixeles de cobre de 1,80 mm, paso de 1,72 mm y una extension de parche de 13,84 mm excluyendo alimentaciones. Se emplean simetrias de layout con aumento (*augmentation*) consciente de los puertos. La variante TopoRing incorpora caracteristicas de topologia para regiones encerradas.

El sistema combina modelos pasivos (prediccion de parametros S de las redes de adaptacion de entrada y salida, IMN/OMN) con modelos activos especificos del transistor CG2H40010F, que predicen el comportamiento del PA completo. La version V14 introduce tres redes LC aprendidas y correcciones separadas puras e hibridas. Existen variantes de ensemble con calibracion explicita de perdidas (`losscalib`), miembros diversos en arquitectura (TopoRing, racional, Cayley) y un flujo de aprendizaje activo para seleccionar candidatos, generar etiquetas independientes y reentrenar el ensemble C4. No se documenta el numero de tokens ni datos de RLHF/DPO, al no tratarse de un modelo de lenguaje.

## Capacidades

- Prediccion de parametros S (ficheros `.s2p`) de redes de adaptacion microstrip pixeladas a partir de mascaras de cobre 8x8.
- Evaluacion de pares IMN/OMN conectados para el transistor CG2H40010F a 29 dBm en seis frecuencias de 2,20 a 2,70 GHz.
- Prediccion de curvas de eficiencia (PAE) y potencia de salida del amplificador completo.
- Diseno inverso: busqueda de layouts objetivo a partir de metas de eficiencia y potencia de salida.
- Soporte de bandas anchas (modelo pasivo UWB de 0,5 a 4 GHz) y bandas estrechas con calibracion de perdidas.
- Flujo de aprendizaje activo para refinar el ensemble con nuevas etiquetas simuladas.
- Regla de decision automatica (aceptar, enviar a balance armonico o rechazar) para el triaje de candidatos.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues en el sentido de los LLM.

## Casos de uso

- Exploracion rapida de layouts de redes de adaptacion: generar y puntuar miles de mascaras 8x8 en segundos para reducir el espacio de busqueda antes de lanzar simulaciones electromagneticas completas en ADS Momentum.
- Diseno inverso de amplificadores de potencia: fijar una meta de PAE y potencia de salida a 29 dBm y obtener candidatos de mascaras IMN/OMN que cumplen el objetivo en la banda 2,20-2,70 GHz.
- Triaje de candidatos en produccion de diseno: aplicar la regla C4 que acepta automaticamente los disenos de alta confianza, envia los dudosos a balance armonico y descarta los inviables, reduciendo el coste computacional de la verificacion.
- Calibracion de circuitos de estabilizacion: usar el nucleo activo especifico del CG2H40010F para evaluar el efecto del circuito de estabilizacion original o del selectivo en frecuencia (variante UWB).
- Aprendizaje activo en bucle: seleccionar los candidatos mas informativos, generar etiquetas independientes con simulacion y reentrenar el ensemble C4 para mejorar la siguiente ronda de diseno.
- Investigacion en sustitucion de simuladores EM: emplear los checkpoints publicados como linea base para comparar arquitecturas (TopoRing, racional, Cayley) en prediccion de parametros S de estructuras microstrip.
- Cribado en banda ancha: con el modelo pasivo UWB de 0,5-4 GHz, filtrar rapidamente redes de adaptacion hibridas antes de un analisis detallado en banda estrecha.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| MAE de S11 en peor caso de banda (V14.4.0, correccion hibrida) | 0,166 dB | 56 holdouts de nucleo historico; frente a 0,371 dB en V14.3 |
| MAE de curva PAE_avs bruta (C4) | 1,458 puntos porcentuales | 29 dBm, seis frecuencias de 2,2 a 2,7 GHz |
| Auditoria ciega Step 8 | 18 de 30 disenos cumplen objetivos | 30 disenos convergidos en ADS; la regla C4 acepto 6, envio 19 a HB y rechazo 5; los 6 aceptados cumplieron |
| Falsa aceptacion conocida | Pair 12 | Documentada en la guia V12 |

No se han publicado resultados de benchmarks adicionales (tipo MMLU, HumanEval o GSM8K) en la informacion disponible, al no ser un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 1.618.917 parametros por miembro en C4, el peso en precision completa ocupa unos pocos MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte PyTorch (RTX 3060 o superior) es suficiente; para entrenamiento o aprendizaje activo se recomienda RTX 4090, A100 o H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna; el tamano del repositorio (0,5 GB) incluye todos los checkpoints, no un unico modelo.
- Opciones de despliegue: inferencia via scripts PyTorch del repositorio fuente (`predict_em.py`, `design_narrowband.py`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un LLM.
- Latencia y throughput: no disponibles; la model card indica que la busqueda exporta candidatos y curvas en segundos, pero sin cifras concretas.
- Dependencias externas: ADS, software puente, PDKs de dispositivo y fabricacion son dependencias externas no incluidas.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (sustitutos neuronales de simulacion EM para redes de adaptacion de PA en RF). Los modelos de la misma familia (C2, C3, C4, V12, V14) se describen en la propia model card, pero no se aportan comparativas con alternativas de terceros.

## Limitaciones y advertencias

- Todos los candidatos generados deben verificarse en ADS; el modelo es un filtro de cribado, no un sustituto de la simulacion final.
- Existe al menos una falsa aceptacion conocida (Pair 12) documentada en la guia V12.
- Las predicciones estan acotadas al transistor CG2H40010F, al sustrato RO4350B de 20 mil y a las condiciones de 29 dBm y 2,20-2,70 GHz (o 0,5-4 GHz en la variante UWB); extrapolar fuera de ese dominio no esta validado.
- La licencia Apache-2.0 cubre el codigo y los pesos liberados, pero ADS, el software puente, los PDKs de dispositivo y la fabricacion son dependencias externas con sus propias condiciones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.
- No se documentan sesgos en el sentido de los LLM, pero si una dependencia fuerte de la distribucion de datos simulados de entrenamiento (Momentum sobre RO4350B), que puede no generalizar a otros sustratos o geometrias.
- La documentacion esta en ingles y el modelo no procesa texto; no aplican consideraciones de idioma o alucinacion textual, pero si el riesgo de predicciones numericas fuera de distribucion.

## Enlaces

- Hugging Face: https://huggingface.co/Ravenqh/rf-ads-surrogate
- Repositorio fuente: https://github.com/Raven49963/pixelpa
- Revision V12: https://github.com/Raven49963/pixelpa/tree/v12.0.0
- Revision V14.4.0: https://github.com/Raven49963/pixelpa/tree/v14.4.0
- Revision de codigo citada: https://github.com/Raven49963/pixelpa/tree/430e41229bc5d027fa1e17177fed9f6a1d9316bc
- Pesos V14.4: https://huggingface.co/Ravenqh/pixelpa/tree/v14.4.0/weights/v14
- Documentacion V14: docs/V14.md (en el repositorio)
- Guia V12: docs/V12.md (en el repositorio)
- Guia de usuario: docs/USER_GUIDE.md (en el repositorio)
- Guia de diseno inverso: docs/INVERSE_DESIGN.md (en el repositorio)
- Guia de aprendizaje activo: docs/ACTIVE_LEARNING.md (en el repositorio)
- Auditoria Step 8: benchmarks/step8_final_ads_verify_summary.json (en el repositorio)
- Galeria de figuras: https://huggingface.co/Ravenqh/pixelpa/blob/main/docs/GALLERY.md
