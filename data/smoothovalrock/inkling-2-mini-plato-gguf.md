# smoothovalrock/Inkling-2-Mini-Plato-GGUF

## Resumen

Inkling-2-Mini-Plato-GGUF es una cuantización GGUF en formato `IQ4_NL` del modelo base `thinkingmachines/Inkling-2-Mini`, publicada por el usuario `smoothovalrock` bajo el proyecto Plato. El modelo base es un MoE de 26.000 millones de parámetros con 24 capas físicas, 48 visitas de profundidad en bucle, 128 expertos enrutados y `top_k=8`. La variante Plato no re-quantiza ni altera los expertos FFN enrutados (el 99,89 % de los pesos), sino que aplica dos adaptadores LoRA en BF16 sobre las 216 matrices de atención y de control del bucle (el 0,108 % de los parámetros): uno orientado a tool calling (BFCL) y otro a código (`Coder-Plato3Pass`).

El objetivo declarado es mejorar el uso de herramientas y reducir la longitud de generación (entre un 17 % y un 30 % menos de tokens en los benchmarks evaluados) sin degradar la precisión. Los resultados publicados en la model card muestran una mejora de +3,58 puntos porcentuales en BFCL completo (76,90 % a 80,48 %) y una reducción de tokens del 17,4 % en esa misma prueba.

Es relevante para desarrolladores que despliegan modelos MoE grandes en local con Ollama, LM Studio o llama.cpp, ya que la cuantización `IQ4_NL` con `imatrix` reduce el repositorio a 32,1 GB y permite ejecución con GPU de consumo mediante `-ngl 999` si la VRAM lo permite. El alcance del recuento de parámetros no está verificado y no debe usarse para inferir el tamaño de los pesos ni la VRAM.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con bucle de profundidad (24 capas fisicas, 48 visitas en bucle, 128 expertos enrutados, top_k=8) |
| Parametros totales | 26B (segun model card); alcance sin verificar |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (valor `-c` en el ejemplo de llama-server; no confirmado como maximo oficial) |
| Tipos de cuantizacion | IQ4_NL (GGUF, con imatrix) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MITNC-1.0 (MIT + No Claude) para los deltas, cuantizacion y evaluaciones; Apache-2.0 para los pesos base upstream |
| Formato de pesos | GGUF (safetensors y adapter_config presentes en el repo para los LoRA) |

## Arquitectura y entrenamiento

El modelo base `thinkingmachines/Inkling-2-Mini` es un transformer MoE con bucle de profundidad: 24 capas físicas que se visitan 48 veces, 128 expertos enrutados con `top_k=8`. La variante Plato congela el 99,89 % de los pesos (los 128 expertos FFN enrutados) y ajusta únicamente 216 matrices BF16 de atención y de control del bucle entre pasadas mediante la superposición ortogonal de dos LoRA entrenados por separado: `ΔW_BFCL-ToolUse` y `ΔW_Coder-Plato3Pass`. La suma se justifica por la ortogonalidad de los subespacios: el coseno de Frobenius global entre ambos deltas es +0,0315 y la mediana por tensor es +0,0048 (ángulo medio de 88,2°), lo que según el autor evita interferencias.

Para el adaptador de código se aplicó una alineación de manifold llamada `3-Pass Orthogonal Procrustes`, que alinea las pasadas 1, 2 y 3 de `layers[10]` del modelo base con activaciones de profundidad 3 en tareas de código. En la ablación controlada de 940 tareas (443 soluciones verificadas + 221 self-replay nativo balanceado, `r=32`, `alpha=64`, 2 épocas), el SFT plano (`armA_sft`) empeoraba -12 tareas en BigCodeBench + LeetCode (46,26 % a 43,46 %), mientras que la variante con `3-Pass Orthogonal Procrustes` (`armB_plato3pass`) se utilizó para el adaptador final. Los detalles del pipeline de entrenamiento, recompilación y scripts de reproducibilidad están en el repositorio `github.com/Clifford-Swartz/platos-key`. No se especifica la composición del dataset de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés.
- Tool calling y function calling, evaluado con BFCL en siete categorías (`live_simple`, `parallel_multiple`, `parallel`, `live_irrelevance`, `multiple`, `live_multiple`, `irrelevance`).
- Generación de código en Python (BigCodeBench `medium_8k`, LiveCodeBench v6) y Verilog/RTL (VerilogEval).
- Razonamiento multi-paso con menor verbosidad: reducción de tokens entre el 17 % y el 30 % respecto al modelo base.
- Compatible con endpoints (`endpoints_compatible`) y con pipelines de generación de texto estándar (`text-generation`).
- No se declaran capacidades de visión, audio ni modo de pensamiento explícito.

## Casos de uso

- Atención al cliente con agentes de herramientas: el modelo puede gestionar conversaciones multi-turno con tool calling, donde las 420 tareas BFCL evaluadas muestran 80,48 % de acierto, adecuado para integraciones con APIs de CRM o soporte.
- Asistentes de IDE con función de autocompletado y generación de código Python: con 47 % en BigCodeBench `medium_8k` y 42,86 % en LiveCodeBench v6, es un modelo de relleno para sugerencias de calidad media-alta en un asistente local.
- Generación de RTL y Verilog para verificación de hardware: 67,95 % en VerilogEval es un resultado competitivo para un MoE cuantizado en GGUF, útil en pipelines de síntesis automatizada.
- Ejecución local en equipos de consumo: la cuantización `IQ4_NL` de 32,1 GB con `-ngl 999` en llama.cpp permite desplegar el modelo en estaciones de trabajo con GPU de gama alta para tareas internas sin coste de API.
- Prototipado en Ollama o LM Studio: el comando `ollama run hf.co/smoothovalrock/Inkling-2-Mini-Plato-GGUF:IQ4_NL` habilita prototipado rápido de aplicaciones de chat en inglés.
- Automatización de flujos internos con menor coste de tokens: dado que reduce entre un 17 % y un 30 % la longitud de generación frente al modelo base, es adecuado para pipelines donde el coste por token de salida importa.
- Integración en servidores compatibles con la API de OpenAI mediante `endpoints_compatible` y `llama-server --jinja`, para entornos de agentes que requieren esquemas JSON de herramientas.

## Benchmarks y rendimiento

Resultados extraídos de la model card con `temperature=0.0`, evaluación pareada McNemar y ejecución determinista en 888 tareas:

| Benchmark | Base | Plato | Delta | Tokens medios (Base → Plato) |
|---|---:|---:|---:|---:|
| BFCL completo (420) | 76,90 % (323/420) | 80,48 % (338/420) | +3,58 % (p = 0,0275) | 236 → 195 (-17,4 %) |
| BigCodeBench medium_8k (200) | 47,00 % (94/200) | 47,00 % (94/200) | 0,00 % (p = 1,00) | 1.889 → 1.317 (-30,3 %) |
| LiveCodeBench v6 (112) | 40,18 % (45/112) | 42,86 % (48/112) | +2,68 % (p = 0,51) | 4.034 → 3.836 (-4,9 %) |
| VerilogEval (156) | 69,23 % (108/156) | 67,95 % (106/156) | -1,28 % (p = 0,84) | 1.518 → 1.072 (-29,4 %) |
| Total (888 tareas) | 64,19 % (570/888) | 65,99 % (586/888) | +1,80 % (p = 0,133) | 17 %–30 % menos tokens |

Desglose por categoría BFCL (7/7 igual o mejor):

| Categoría BFCL | Base | Plato | Delta |
|---|---:|---:|---:|
| live_simple (40) | 67,5 % | 80,0 % | +12,5 % |
| parallel_multiple (60) | 80,0 % | 88,3 % | +8,3 % |
| parallel (60) | 86,7 % | 90,0 % | +3,3 % |
| live_irrelevance (40) | 77,5 % | 80,0 % | +2,5 % |
| multiple (60) | 85,0 % | 86,7 % | +1,7 % |
| live_multiple (120) | 66,7 % | 67,5 % | +0,8 % |
| irrelevance (40) | 85,0 % | 85,0 % | 0,0 % |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio cuantizado en `IQ4_NL` ocupa 32,1 GB en disco, por lo que la inferencia completa requiere aproximadamente 32–36 GB de VRAM o memoria unificada (el propio mantenedor advierte del alcance sin verificar del recuento de parámetros).
- GPU recomendadas: A100 40/80 GB, H100 80 GB, dos RTX 4090 de 24 GB o una única RTX 4090 con descarga parcial a CPU mediante `-ngl` limitado. No es una cuantización que quepa íntegra en una GPU de consumo de una sola unidad de 24 GB.
- Despliegue: Ollama (`ollama run hf.co/smoothovalrock/Inkling-2-Mini-Plato-GGUF:IQ4_NL`), LM Studio (`lms get`), llama.cpp (`llama-server -hf ... -c 32768 -ngl 999 -fa on --jinja`). No se documenta soporte para vLLM ni TGI.
- Latencia y throughput: no disponibles de forma directa. La model card reporta una reducción de tokens de salida del 17 %–30 % frente al modelo base, lo que se traduce proporcionalmente en latencia por respuesta.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini-Plato (IQ4_NL) | MoE con bucle, 26B | 32.768 tokens (valor de ejemplo) | MITNC-1.0 + Apache-2.0 base | Hugging Face GGUF (Ollama/LM Studio/llama.cpp) |
| Inkling-2-Mini (base) | MoE con bucle, 26B | no disponible en la ficha | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-Plato-v5 (referencia citada) | MoE, 35B/3B activos | no disponible | no disponible en la ficha | Hugging Face (colección Plato) |
| Modelos comparables en la misma categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo idioma inglés (`en`); no se garantiza calidad en castellano u otros idiomas.
- Riesgo de alucinación inherente a modelos de generación de 26B; el benchmark BFCL muestra un 19,5 % de fallos en tool calling, lo que exige validación en producción.
- Licencia dual: los deltas, cuantizaciones y evaluaciones usan MITNC-1.0 (MIT + No Claude), que restringe usos relacionados con Claude según el autor; los pesos base upstream mantienen Apache-2.0. Verificar compatibilidad con el caso de uso comercial previo al despliegue.
- El alcance de parámetros no está verificado; cualquier planificación de VRAM debe revisarse con pruebas reales.
- La cuantización `IQ4_NL` introduce pérdida de precisión; los benchmarks reportados pueden no reproducirse exactamente en entornos distintos.
- El adaptador `Coder-Plato3Pass` se entrenó con una ablación específica que no mejoró BigCodeBench (delta 0 %); las expectativas de mejora en código deben ser moderadas.
- Reducción de tokens documentada en `temperature=0.0`; el calentamiento a otras temperaturas puede alterar la verbosidad realizada.

## Enlaces

- Hugging Face: https://huggingface.co/smoothovalrock/Inkling-2-Mini-Plato-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio de código y scripts: https://github.com/Clifford-Swartz/platos-key
- Substack del autor: https://smoothovalrock.substack.com
- X/Twitter del autor: https://x.com/SmoothOvalRock
- Colección Plato Distills (Qwen4 y coding distills): https://huggingface.co/collections/smoothovalrock/plato-token-efficient-qwen4-and-coding-distills-6b23bd1498a184edcbe58389
- Colección Muse Glimmer 1.5: https://huggingface.co/collections/smoothovalrock/plato-muse-glimmer-15-native-int4-and-heretic-ggufs-6b2750599166be37cabc2400
- Colección Nemotron Cascade 3: https://huggingface.co/collections/smoothovalrock/plato-nemotron-cascade-3-hybrid-mamba-moe-and-heretic-ggufs-6b301af24fdd601f5154e89c
