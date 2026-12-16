# wolframko/Strelka-V2-Box-60M

## Resumen
Strelka-V2-Box-60M es un adaptador LoRA multimodal de "system-one" para grounding espacial y uso de ordenador, desarrollado por wolframko sobre el modelo base congelado Qwen/Qwen4-35B-A3B. Ocupa 65,0 MiB en disco (66,87 MiB de VRAM en GPU) y se despliega en la ranura 1 de Strata (kjev=1) junto a su modelo compañero Strelka-V2 (kjev=2), sin penalización medible en chat normal (kjev=0).

El adaptador incorpora 188 LoRA en FP16 (r=64) repartidos entre las 8 capas superiores de atención completa QSA, 18 capas superiores GatedDeltaNet y 24 routers MoE. Su función es resolver la localización precisa de elementos de interfaz (bounding boxes de 4 bordes) y el razonamiento de tipo "system-one" para agentes que operan GUIs, con soporte para ruso e inglés bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen4-35B-A3B (atención QSA no causal top-8, capas GatedDeltaNet y routers MoE) |
| Parametros totales | 188 adaptadores LoRA FP16 con r=64; tamaño del repo 0,4 GB; archivo principal 65,0 MiB |
| Parametros activos | No disponible (modelo base MoE Qwen4-35B-A3B, sin desglose de activos del adaptador) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP16 (adaptadores); checkpoint PyTorch; binario KJL v2 propietario |
| Idiomas soportados | Ruso (ru), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.kjel` (KJL v2 binario), `.pt` (PyTorch), `eval_summary.json` |

## Arquitectura y entrenamiento
El adaptador se compone de 188 LoRA de rango 64 en FP16 aplicados sobre las 8 capas superiores de atención completa QSA, 18 capas superiores GatedDeltaNet y 24 routers MoE del modelo base Qwen4-35B-A3B. Incluye un conmutador de atención QSA no causal top-8, una lectura calibrada de 255 vías y un cabezal de grounding de bounding box de 128 bins y 4 bordes (top/bottom/left/right).

Los pesos resultan de un weight-soup entre los pasos 400, 1200 y final, con temperatura plegada linealmente (s = 1,08). El adaptador se despliega en la ranura 1 de Strata (kjev=1) junto a Strelka-V2 (kjev=2) y no añade latencia en modo chat (kjev=0). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

## Capacidades
- Grounding espacial de GUIs: localización de elementos mediante bounding boxes de 4 bordes (top/bottom/left/right) con 128 bins.
- Computer use: triaje de pantalla, verificación post-acción y operación de navegador.
- Multimodalidad: procesamiento de capturas de pantalla y elementos visuales de interfaz.
- Razonamiento "system-one": modo de decisión rápida conmutable mediante el slot kjev.
- Soporte A2UI: widgets, renderizado y auditoría semántica con salvaguardas de takeover.
- Capacidades multilingües en ruso e inglés.
- Conmutación de atención QSA no causal top-8 para grounding preciso.
- No se documenta soporte explícito de tool calling ni de agentes multi-paso más allá del flujo de computer use descrito.

## Casos de uso
- Automatización de escritorio: el adaptador localiza botones, iconos y campos de texto en capturas de macOS y Windows (95,62% de precisión en ScreenSpot-v2) para guiar clics de un agente.
- Agentes de navegador: con 100% en CU-Octopus, permite triaje de pantalla y verificación post-acción en flujos web automatizados.
- Extracción de datos de documentos: con 100% en facturas y dashboards en eval_box, sirve para localizar campos y regiones en documentos escaneados.
- Auditoría de interfaces A2UI: evalúa widgets y renderizado con salvaguardas de takeover (99,33%), útil en pipelines de QA visual.
- Asistentes de atención al cliente en ruso: el benchmark T1-RU (77,00%) lo hace apto para consultas empresariales en ruso con calibración de confianza (ECE 0,0708).
- Clasificación y enrutado de consultas: BANKING77 (95,0%) y BoolQ (91,67%) permiten usarlo como clasificador de intenciones en producción.
- Análisis de gráficos y paneles: con 100% en gráficos sintéticos y dashboards, resulta adecuado para interpretar visualizaciones en informes.

## Benchmarks y rendimiento

| Benchmark | Resultado | Detalles |
|---|---:|---|
| ScreenSpot-v2 (Click Acc) | 95,62% | macOS Text 97,5%, macOS Icon 95,0%, Windows Text 95,0%, Windows Icon 95,0% (IoU@50 = 57,5%) |
| eval_box (IoU@50 / mIoU) | 94,0% / 87,7% | UI Charts 100,0% (97,3% mIoU), Dashboards 100,0% (99,0%), Invoices 100,0% (96,3%), COCO Real 90,62% |
| CU-Octopus | 100,0% | Browser / Screen Triage / Post-Action Verification (Brier 0,0027) |
| A2UI + Takeover Safety | 99,33% | Widget, Render, Semantic Audit, Takeover |
| eval_600 | 89,83% | MMLU-Pro 72,5%, BANKING77 95,0%, BoolQ 91,67%, HellaSwag 98,33%, ru_enterprise 91,67% (Brier 0,0727) |
| T1-RU (500 preguntas en ruso) | 77,00% | ECE 0,0708, Brier 0,1660 |
| Jev-Vis / eval_vision | 91,25% / 100,0% | BLINK 93,75%, CV-Bench 88,75%, gráficos/dashboards/facturas sintéticos 100,0% |

## Requisitos de hardware
- VRAM del adaptador: 66,87 MiB en GPU (65,0 MiB en disco); requiere además el modelo base Qwen4-35B-A3B cargado.
- Modelo base Qwen4-35B-A3B: no se dispone de requisitos de VRAM del base en la información proporcionada; por su naturaleza MoE de 35B requiere GPU de gama alta (A100/H100) o cuantización agresiva para consumer.
- Adaptador compañero Strelka-V2: 210,8 MiB en INT8.
- Despliegue: binario Strata KJL v2 (slot 1, kjev=1) con corrección de permutación GDN V-head `[16,2]→[2,16]` en `kordon_jev.cu`; checkpoint PyTorch `.pt` para carga directa.
- Latencia: 0,000 ms de sobrecoste en chat normal (kjev=0).
- No se documentan opciones vLLM, llama.cpp, Ollama ni TGI para este adaptador.

## Comparativa con modelos similares
No se dispone de datos de modelos comparables en la información proporcionada. El único modelo relacionado documentado es su compañero Strelka-V2 (210,8 MiB INT8, `JointSchemaHead` causal de 1-prefill), que opera en la ranura 2 y complementa a este adaptador en lugar de competir con él.

## Limitaciones y advertencias
- Solo soporta ruso e inglés; no se documentan otros idiomas.
- El adaptador depende del modelo base Qwen4-35B-A3B congelado y de la infraestructura Strata; el binario KJL v2 requiere la corrección de permutación GDN V-head en `kordon_jev.cu`.
- El formato `.kjel` es propietario y no estándar, lo que limita su portabilidad fuera del ecosistema Strata.
- No se documentan sesgos conocidos ni tasas de alucinación específicas.
- El rendimiento en ruso (T1-RU 77,00%) es inferior al de inglés en los benchmarks presentados.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B debe verificarse por separado.
- No se detalla la longitud de contexto soportada, lo que impide evaluar su idoneidad en tareas de contexto largo.

## Enlaces
- Hugging Face: https://huggingface.co/wolframko/Strelka-V2-Box-60M
- Modelo compañero Strelka-V2: https://huggingface.co/wolframko/Strelka-V2
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper técnico (referenciado en la model card): `paper/strelka_v2_paper.pdf` dentro del repositorio
