# wolframko/Strelka-V2-Box-60M

## Resumen
Strelka-V2-Box-60M es un adaptador LoRA multimodal de 65 MiB especializado en grounding espacial y tareas de computer use, desarrollado por Roman Khomutov (wolframko, Winvestor y DSTU) y Artem Parshin (DSTU). Se construye sobre encima del backbone Qwen4-35B-A3B congelado (un transformer MoE con atencion QSA full-attention y capas GatedDeltaNet) y actua como un modulo de "System-One": responde en un unico pase con baja latencia a preguntas de localizacion de elementos UI y predicciones de ventana.

El modelo resuelve un problema concreto en agentes de computer use: determinar donde hacer clic, que widgets existen en una pantalla y si una accion es segura, todo con una precision informada por benchmarks held-out (por ejemplo, 95,62 % de ScreenSpot-v2 y 100 % en CU-Octopus). Se despliega en el slot 1 de un runtime denominado Strata junto con su modelo companero Strelka-V2 (decision causal) y anade 0,000 ms de sobrecarga a la conversacion normal via el toggle kjev=0, lo que permite combinar razonamiento conversacional y snapshots rapidos de UI.

Su relevancia practica radica en la eficiencia: con 65 MiB de pesos (66,87 MiB de VRAM en GPU FP16) aporta grounding de cajas delimitadoras y una cabeza de lectura calibrada de 255 vias sin reentrenar el backbone. La licencia Apache-2.0 y la publicacion de un technical paper lo posicionan como una contribucion reproducible dentro del ecosistema Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA multimodal sobre backbone de transformer híbrido (QSA full-attention + GatedDeltaNet + MoE), con cabeza de lectura 255-way y regresión de bounding-box 128-bin |
| Parametros totales | El adaptador ocupa 65,0 MiB de peso real (66,87 MiB en GPU FP16). El backbone base Qwen4-35B-A3B se carga por separado |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | LoRA en FP16; el resto del modulo se entrega como pesos FP16 y binario KJL v2. No se especifican otros niveles de cuantizacion |
| Idiomas soportados | Ruso (ru), ingles (en) |
| Licencia | Apache-2.0 (conservar LICENSE y NOTICE segun la seccion 4(d)) |
| Formato de pesos | Checkpoint PyTorch (`.pt`) y binario propietario Strata KJL v2 (`.kjel`) |

## Arquitectura y entrenamiento
El adaptador esta compuesto por 188 adaptadores LoRA con rango 64 en FP16, insertados en tres sub-conjuntos: las 8 capas QSA full-attention superiores, 18 capas superiores de GatedDeltaNet y 24 routers MoE. La cabeza de salida combina un mecanismo de atencion QSA no causal top-8 conmutable, una lectura calibrada de 255 vias y un decoder de bounding box de 128 bins y cuatro bordes (top/bottom/left/right). El modelo funciona como "System-One", es decir, una prediccion de un unico paso sin bucles de razonamiento, orientada a grounding espacial y verificacion de UI.

Los pesos finales son una media (weight soup) de tres checkpoints obtenidos en los pasos 400, 1200 y final del entrenamiento, con temperatura plegada linealmente con un factor s = 1,08. No se documenta de forma detallada en la informacion disponible el volumen total de tokens de entrenamiento, la composicion exacta del dataset ni si se empleo RLHF o DPO; la model card remite al corpus Strelka-Corpus y al technical paper para estos detalles. El despliegue se integra en el runtime Strata mediante los modos kjev=0 (chat normal, sin sobrecarga), kjev=1 (este adaptador de grounding) y kjev=2 (el companero Strelka-V2 de decision causal).

## Capacidades
- Grounding espacial: prediccion de bounding boxes con cuatro bordes (top/bottom/left/right) y resolucion de 128 bins por eje.
- Grounding UI / computer use: identificacion de elementos interactivos (botones, iconos, campos, enlaces) y verificacion post-accion.
- Triage de pantallas y navegador: clasificacion de estados de UI con calibracion documentada (Brier 0,0027 en CU-Octopus).
- Cabeza de lectura 255-way: clasificacion calibrada de etiquetas, acciones y auditoria semantica.
- Soporte de A2UI y Takeover Safety: evaluacion de widgets, renders y condiciones de seguridad para toma de control.
- Capacidades multimedia: analisis de imagenes, BLINK y CV-Bench, con rendimiento documentado en vision (91,25 % / 100 %).
- Multilingue limitado a ruso e ingles.
- Atencion QSA no causal top-8 conmutable: permite alternar entre inferencia estandar y modo atencion global segun la tarea.
- Companion decision model: Strelka-V2 (210,8 MiB INT8) opera de forma complementaria para decisiones causales.
- No se documenta soporte explicito de tool calling, function calling, agentes multi-paso ni modos thinking.

## Casos de uso
- Agentes de computer use para escritorio: el adaptador devuelve coordenadas de clic directamente desde una captura de pantalla, y es adecuado porque alcanza 95,62 % en ScreenSpot-v2 sin necesidad de un pipeline de grounding independiente.
- Automatizacion de facturas y documentos: localiza campos (importes, fechas, IDs) con resolucion de bounding box (100 % de IoU@50 en el subconjunto de facturas de eval_box), lo que lo hace apto para extraccion estructurada sin OCR completo.
- Auditoria de dashboards y graficos UI: detecta widgets y claves en paneles complejos con mIoU documentada (99,0 % en dashboards), util para verificaciones automaticas de regresion visual.
- Triage de navegador en copilotos: clasifica el estado de una pagina tras una accion (CU-Octopus browser 100 %) con Brier 0,0027, lo que permite integrarlo como paso de verificacion post-accion.
- Verificacion post-render en pipelines de diseño A2UI: audita widgets, render y condiciones de takeover (99,33 % de acierto en la suite A2UI + Takeover Safety).
- Asistente de escritorio en ruso o ingles: la combinacion con Qwen4-35B-A3B ofrece respuesta conversacional y, cuando se activa kjev=1, snapshots espaciales, util para entornos bilingues ru/en.
- Control de calidad de agente en produccion: como System-One de un unico pase no anade latencia perceptible (0,000 ms en modo chat), ideal como filtro rapido antes de ejecutar acciones reales.

## Benchmarks y rendimiento

| Benchmark | Resultado | Detalles |
|---|---:|---|
| ScreenSpot-v2 Overall Click Acc | 95,62 % | macOS Text 97,5 %, macOS Icon 95,0 %, Windows Text 95,0 %, Windows Icon 95,0 % (IoU@50 = 57,5 %) |
| eval_box (IoU@50 / Mean IoU) | 94,0 % / 87,7 % | UI Charts 100,0 % (97,3 % mIoU), Dashboards 100,0 % (99,0 %), Invoices 100,0 % (96,3 %), COCO Real 90,62 % |
| CU-Octopus (Computer Use) | 100,0 % | Browser / Screen Triage / Post-Action Verification (Brier 0,0027) |
| A2UI + Takeover Safety | 99,33 % | Widget, Render, Semantic Audit, Takeover |
| eval_600 | 89,83 % | MMLU-Pro 72,5 %, BANKING77 95,0 %, BoolQ 91,67 %, HellaSwag 98,33 %, ru_enterprise 91,67 % (Brier 0,0727) |
| T1-RU (500 preguntas en ruso) | 77,00 % | ECE 0,0708, Brier 0,1660 |
| Jev-Vis / eval_vision | 91,25 % / 100,0 % | BLINK 93,75 %, CV-Bench 88,75 %, Synthetic Charts/Dashboards/Invoices 100,0 % |

## Requisitos de hardware
- VRAM estimada del adaptador: 66,87 MiB en GPU FP16; en CPU/PyTorch el checkpoint `.pt` ocupa alrededor de 65 MiB.
- Backbone Qwen4-35B-A3B: no disponible en la informacion suministrada, pero al ser un MoE de 35B con activos A3B, el requisito de VRAM depende de la cuantizacion del backbone y no del adaptador.
- GPU recomendadas: no disponible. El adaptador en si cabe en cualquier GPU consumer, ya que solo anade decenas de MiB.
- Cabe en GPU consumer: si, al menos el adaptador (66,87 MiB); el backbone Qwen4-35B-A3B requiere una GPU de mayor capacidad o cuantizacion.
- Opciones de despliegue: runtime Strata con los modos kjev=0/1/2 y `kordon_jev.cu` para el fix de permutation GDN V-head `[16,2]→[2,16]` necesario al cargar el binario KJL v2. No se documenta soporte directo en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,000 ms de sobrecarga declarada en modo chat (kjev=0). Para el modo grounding (kjev=1) no se reportan cifras de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Rol | Tamaño adaptador | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Strelka-V2-Box-60M | Grounding espacial y UI system-one | 65,0 MiB (66,87 MiB VRAM FP16) | No disponible | ScreenSpot-v2 95,62 %; CU-Octopus 100 % | Apache-2.0 | HF wolframko/Strelka-V2-Box-60M |
| Strelka-V2 (companion) | Decision causal JointSchemaHead | 210,8 MiB INT8 | No disponible | No disponible en esta ficha | Apache-2.0 | HF wolframko/Strelka-V2 |
| Qwen4-35B-A3B (base) | Backbone generalista | Backbone completo | No disponible | No reportado para este adaptador | Apache-2.0 | HF Qwen/Qwen4-35B-A3B |

No se dispone de comparativas con otros adaptadores de grounding UI de terceros en la informacion suministrada.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos concretos en la model card; al estar entrenado sobre Qwen4-35B-A3B hereda los del backbone.
- Riesgo de alucinacion: no se reportan tasas de alucinacion; los benchmarks muestran calibracion (ECE/Brier) pero no cobertura de casos fuera de distribucion.
- Limitaciones de idioma: solo ruso e ingles; tareas fuera de esos idiomas requieren validacion previa.
- Limitaciones de contexto: la longitud de contexto efectiva del adaptador no se especifica; depende del backbone Qwen4-35B-A3B.
- Restricciones de licencia: Apache-2.0 con la obligacion de la seccion 4(d) de conservar LICENSE y NOTICE; se pide ademas atribucion a los autores y enlace al repositorio.
- Caveats de produccion: requiere el runtime Strata con `kordon_jev.cu` y el fix de permutation GDN V-head `[16,2]→[2,16]`; sin este fix el adaptador puede no cargar correctamente. El adaptador no funciona de forma autonoma: necesita el backbone Qwen4-35B-A3B congelado y el companion Strelka-V2 si se quiere el modo decision.
- Uso de benchmarks: los resultados reportados son held-out segun la model card, pero no hay una validacion independiente publicada en la informacion disponible.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/wolframko/Strelka-V2-Box-60M
- Modelo companero Strelka-V2: https://huggingface.co/wolframko/Strelka-V2
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Coleccion Strelka: https://huggingface.co/collections/wolframko/strelka-6b22b29b1cdddcb78f42cba7
- Corpus de entrenamiento: https://huggingface.co/datasets/wolframko/Strelka-Corpus
- Paper tecnico PDF: dentro del repositorio en `paper/strelka_v2_paper.pdf`
- Perfil del autor: https://huggingface.co/wolframko
- Perfil del coautor: https://huggingface.co/apararti
- Sitio de Winvestor: https://winvestor.ru/
