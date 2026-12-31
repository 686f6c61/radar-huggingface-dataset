# wolframko/Strelka-V2-Box-60M

## Resumen

Strelka-V2-Box-60M es un adaptador LoRA multimodal orientado a "system-one" y grounding de interfaz grafica (GUI), desarrollado por Roman Khomutov (wolframko, Winvestor, DSTU) y Artem Parshin (apararti, DSTU). Se monta sobre el backbone congelado Qwen/Qwen4-35B-A3B y su funcion principal es predecir las cuatro aristas (top, bottom, left, right) de un elemento objetivo en pantalla, con 128 bins por arista, para tareas de computer-use y grounding espacial.

El adaptador ocupa 65,0 MiB en formato KJL v2 (66,87 MiB de VRAM) y se carga en el slot 1 de Strata (`kjev=1`). Su relevancia radica en que logra 95,62% de precision de clic en ScreenSpot-v2 y 94,0% de IoU@50 en `eval_box` con un coste de VRAM minimo sobre un backbone de 35B parametros con arquitectura MoE dispersa. Esta acompanado de un segundo slot opcional (`kjev=2`) para el adaptador de decision INT8 `strelka_v2_int8.sv2`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA multimodal "System-One" sobre backbone Qwen4-35B-A3B (QSA full-attention + GatedDeltaNet + MoE); 188 modulos LoRA FP16 (`r=64`) en las 8 capas superiores QSA, 18 capas GatedDeltaNet y 24 routers MoE |
| Parametros totales | 60M (adaptador); backbone base 35B (congelado) |
| Parametros activos | No disponible (aplicable al backbone MoE A3B, no al adaptador) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Adaptador en FP16 (LoRA); backbone no disponible en la informacion |
| Idiomas soportados | Ruso (ru), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | KJL v2 (`strelka_v2_box_60m.kjl`, 65,0 MiB) y checkpoint PyTorch (`strelka_v2_box_60m.pt`) |

## Arquitectura y entrenamiento

El adaptador emplea 188 modulos LoRA FP16 con rango `r=64` distribuidos sobre las 8 capas superiores de atencion completa QSA, 18 capas GatedDeltaNet y 24 routers MoE del backbone congelado Qwen4-35B-A3B. Las 8 capas QSA superiores pueden conmutar a atencion no causal. La cabeza de salida combina un readout calibrado de 255 vias junto a una cabeza de caja de 4 aristas (top/bottom/left/right) con 128 bins por arista. Los pesos finales se obtuvieron promediando los checkpoints de los pasos 400, 1200 y el checkpoint final, y plegando linealmente la temperatura (`s = 1.08`) en los pesos.

El cargador requiere la permutacion GDN V-head `[16,2]→[2,16]` en `kordon_jev.cu`. El slot 2 (`kjev=2`) puede alojar `strelka_v2_int8.sv2` de wolframko/Strelka-V2, un adaptador de decision INT8 de 210,8 MiB con `JointSchemaHead` causal de prefill unico; ambos slots comparten backbone. Con `kjev=0`, el chat normal incurre en 0,000 ms de sobrecoste. No se proporcionan datos concretos sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset, aunque se referencia el corpus `wolframko/Strelka-Corpus`.

## Capacidades

- Grounding espacial de GUI: prediccion de cajas en 4 aristas con 128 bins por arista.
- Computer-use: interpretacion de pantallas, triage y verificacion post-accion.
- Multimodal: procesamiento de imagen y texto (UI, charts, dashboards, facturas, COCO real).
- Decision estructurada mediante el adaptador opcional INT8 con `JointSchemaHead`.
- Salida calibrada de 255 vias con probabilidades y metricas Brier/ECE reportadas.
- Soporte de UI A2UI (widget, render, auditoria semantica y takeover safety).
- Idiomas: ruso e ingles.
- Razonamiento asociado al backbone Qwen4-35B-A3B (no especifico del adaptador).
- No se documenta tool calling ni function calling en la informacion disponible.

## Casos de uso

- Automatizacion de escritorio y computer-use agents: el adaptador localiza y delimita controles exactos (texto e iconos en macOS y Windows) con 95,62% de precision de clic en ScreenSpot-v2, apto para agentes que pulan interfaces reales.
- Verificacion post-accion en entornos RPA: con 100% en CU-Octopus (Browser / Screen Triage / Post-Action Verification, Brier 0.0027), sirve para comprobar tras un clic que la UI ha cambiado segun lo esperado.
- Extraccion de campos en facturas y dashboards: `eval_box` reporta 100,0% en facturas (mIoU 96,3%) y dashboards (mIoU 99,0%), apropiado para pipelines de document AI que requieren bounding boxes precisas.
- Auditoria y "takeover safety" de interfaces generadas: el componente A2UI + Takeover Safety alcanza 99,33%, util para validar widgets y renders antes de liberar una interfaz generada automaticamente.
- Clasificacion y moderacion empresarial en ruso e ingles: resultados de 95,0% en BANKING77, 91,67% en BoolQ y 91,67% en `ru_enterprise` permiten usarlo como cabecera de decision en sistemas de soporte.
- Triage de pantallas en asistencia remota: el grounding de iconos y texto sobre Windows y macOS permite automatizar la identificacion de controles en sesiones de soporte tecnico.
- Evaluacion de robustez visual: 91,25% en Jev-Vis / `eval_vision` (BLINK 93,75%, CV-Bench 88,75%) lo hace apto para tareas de comprension visual de graficos y tablas.

## Benchmarks y rendimiento

| Benchmark | Resultado | Detalles |
|---|---|---|
| ScreenSpot-v2 (click accuracy) | 95,62% | macOS Text 97,5%, macOS Icon 95,0%, Windows Text 95,0%, Windows Icon 95,0% (IoU@50 = 57,5%) |
| `eval_box` (IoU@50 / mean IoU) | 94,0% / 87,7% | Charts 100,0% (97,3% mIoU), Dashboards 100,0% (99,0%), Invoices 100,0% (96,3%), COCO Real 90,62% |
| CU-Octopus (Computer Use) | 100,0% | Browser / Screen Triage / Post-Action Verification (Brier 0,0027) |
| A2UI + Takeover Safety | 99,33% | Widget, Render, Semantic Audit, Takeover |
| `eval_600` | 89,83% | MMLU-Pro 72,5%, BANKING77 95,0%, BoolQ 91,67%, HellaSwag 98,33%, `ru_enterprise` 91,67% (Brier 0,0727) |
| T1-RU (500 preguntas en ruso) | 77,00% | ECE 0,0708, Brier 0,1660 |
| Jev-Vis / `eval_vision` | 91,25% / 100,0% | BLINK 93,75%, CV-Bench 88,75%, Charts/Dashboards/Invoices sinteticos 100,0% |

## Requisitos de hardware

- VRAM del adaptador: 66,87 MiB en GPU (archivo KJL v2 de 65,0 MiB); el backbone Qwen4-35B-A3B congelado requiere VRAM adicional no especificada en la informacion.
- Slot opcional INT8 (`strelka_v2_int8.sv2`): 210,8 MiB, comparte backbone.
- GPU recomendadas: no disponibles en la informacion; el backbone MoE de 35B implica, en terminos generales, GPUs de clase datacenter (A100, H100) o configuraciones multi-GPU para el backbone completo, pero no hay datos confirmados.
- Encaje en GPU de consumo: no disponible; el adaptador en si cabe en cualquier GPU con >100 MiB libres, aunque depende del backbone.
- Opciones de despliegue: runtime Strata con slots `kjev=1` (y `kjev=2` opcional) sobre `Qwen4-35B-A3B`; requiere la permutacion GDN V-head `[16,2]→[2,16]` en `kordon_jev.cu`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; se indica que con `kjev=0` el chat normal incurre en 0,000 ms de sobrecoste.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Strelka-V2-Box-60M | 60M (adaptador), 35B backbone | No disponible | ScreenSpot-v2 95,62%; eval_box IoU@50 94,0% | Apache-2.0 | Hugging Face (wolframko/Strelka-V2-Box-60M) |
| wolframko/Strelka-V2 (`strelka_v2_int8.sv2`) | 210,8 MiB (adaptador INT8) | No disponible | No disponible (decision estructurada) | No disponible | Hugging Face |
| Modelos SOTA de GUI grounding (p. ej. UGround, OS-Atlas) | No disponible | No disponible | No disponible en la informacion | No disponible | No disponible |

Las alternativas fuera de la coleccion Strelka no se han encontrado en la informacion proporcionada; no hay datos comparativos disponibles.

## Limitaciones y advertencias

- Solo admite dos idiomas (ruso e ingles); no se documenta cobertura multilingue adicional.
- Depende del backbone congelado Qwen4-35B-A3B y del runtime Strata con la permutacion GDN V-head en `kordon_jev.cu`; no se documenta portabilidad a otros runtimes.
- El rendimiento reportado corresponde a benchmarks internos y conjuntos como ScreenSpot-v2, CU-Octopus, A2UI y `eval_600`; se desconoce la robustez frente a dominios no cubiertos (juegos, software CAD, interfaces muy densas).
- El propio autor advierte que un clic puede caer dentro del control correcto aunque la caja predicha se extienda mucho mas alla (IoU@50 = 57,5%), por lo que no debe usarse como delimitador fino sin revision adicional.
- El sesgo del modelo esta heredado del backbone Qwen4-35B-A3B; no se detallan sesgos conocidos.
- Riesgo de alucinacion: no se proporcionan metricas especificas de alucinacion, aunque se reportan metricas de calibracion (ECE 0,0708, Brier 0,1660 en T1-RU; Brier 0,0727 en `eval_600`).
- Licencia Apache-2.0: se permite uso comercial respetando las clausulas de redistribucion; las redistribuciones y derivados deben conservar `LICENSE` y `NOTICE` (Seccion 4(d)) y se pide atribucion a los autores y enlace al repositorio.
- No se documenta soporte de tool calling ni de function calling, lo que limita su integracion directa en pipelines que esperen ese protocolo.
- El checkpoint en formato `.pt` y el binario KJL v2 no son formatos GGUF ni safetensors; no se documenta conversion a estos formatos.

## Enlaces

- Hugging Face: https://huggingface.co/wolframko/Strelka-V2-Box-60M
- Paper (PDF): ./paper/strelka_v2_paper.pdf (relativo al repositorio)
- Coleccion Strelka: https://huggingface.co/collections/wolframko/strelka-6b22b29b1cdddcb78f42cba7
- Corpus Strelka: https://huggingface.co/datasets/wolframko/Strelka-Corpus
- Adaptador de decision INT8 (Strelka-V2): https://huggingface.co/wolframko/Strelka-V2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Perfil del autor: https://huggingface.co/wolframko
- Perfil del coautor: https://huggingface.co/apararti
- Winvestor: https://winvestor.ru/
