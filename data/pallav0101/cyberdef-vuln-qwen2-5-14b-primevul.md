# pallav0101/cyberdef-vuln-qwen2.5-14b-primevul

## Resumen

`cyberdef-vuln-qwen2.5-14b-primevul` es un adaptador LoRA (PEFT) entrenado sobre el modelo base Qwen/Qwen2.5-14B-Instruct por Pallav Pokhriyal, orientado a la deteccion defensiva de vulnerabilidades en codigo. Dado un fragmento de codigo, el adaptador emite una de dos etiquetas: `VERDICT: VULNERABLE` o `VERDICT: SAFE`. No genera exploits ni parchea codigo: funciona como una senal de triaje para revisores humanos.

El adaptador se entreno con QLoRA (4-bit nf4, r=16, alpha=32) sobre el split de entrenamiento de PrimeVul, sin usar salidas de modelos ni de APIs comerciales como datos de entrenamiento. Forma parte de un estudio de escalado (1.5B, 7B, 14B, 32B) cuyas conclusiones principales han sido retiradas en la version 5 del paper asociado.

La relevancia actual del repositorio es fundamentalmente de reproducibilidad: el autor lo mantiene con los pesos sin cambios para que los enlaces previos sigan funcionando, pero lo marca explicitamente como superado (*superseded*) por otro modelo (`pallav0101/cyberdef-advisory-verify-qwen3.8-27b`) y advierte de que sus cifras anteriores de rendimiento y calibracion estan retiradas y no deben citarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen2.5-14B-Instruct (transformer decoder-only) |
| Parametros totales | No disponible (adaptador LoRA r=16, alpha=32; el modelo base tiene ~14B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-14B-Instruct) |
| Tipos de cuantizacion | QLoRA 4-bit nf4 para entrenamiento; el adaptador es compatible con el modelo base en safetensors |
| Idiomas soportados | No disponible |
| Licencia | MIT (adaptador); modelo base Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, ~0.3 GB de repo) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32 montado sobre Qwen/Qwen2.5-14B-Instruct, un transformer decoder-only de ~14B parametros. El entrenamiento se realizo con QLoRA en precision 4-bit nf4 sobre el split de entrenamiento del dataset PrimeVul, empleando la misma receta que el adaptador de 7B del mismo estudio.

No se usaron salidas generadas por modelos ni de APIs comerciales como datos de entrenamiento. El autor indica que este adaptador de 14B no fue controlado por longitud (length-controlled), a diferencia de las mediciones corregidas que se hicieron para el adaptador de 7B, por lo que existe el riesgo de que el modelo este explotando la longitud de la funcion como senal predictiva en lugar del comportamiento del codigo. No se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, RLHF/DPO, etc.) en la informacion disponible.

## Capacidades

- Clasificacion binaria de codigo como vulnerable o seguro mediante las etiquetas `VERDICT: VULNERABLE` y `VERDICT: SAFE`.
- Deteccion defensiva de vulnerabilidades (blue-team) orientada a triaje de codigo C/C++ (dataset PrimeVul).
- Generacion de texto conversacional heredada del modelo base Qwen2.5-14B-Instruct (pipeline `text-generation`, etiqueta `conversational`).
- No genera exploits ni parches de codigo; su salida es una etiqueta de veredicto.
- Soporte de tool calling, agentes, razonamiento multi-paso, vision o audio: no disponible / no documentado para este adaptador.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Triaje asistido de revisiones de codigo: el adaptador puede preclasificar funciones C/C++ candidatas a contener vulnerabilidades antes de que un revisor humano las inspeccione, reduciendo el volumen de codigo a examinar manualmente.
- Investigacion academica sobre deteccion de vulnerabilidades con LLM: sirve como punto de comparacion reproducible (14B) dentro del estudio de escalado del autor, junto con los adaptadores de 1.5B, 7B y 32B.
- Reproducibilidad de resultados publicados: al conservarse los pesos sin cambios, permite replicar experimentos y auditorias sobre las cifras originales del paper (incluidas las retiradas).
- Senal auxiliar en pipelines de analisis estatico: puede combinarse con herramientas SAST como una capa adicional de puntuacion, siempre con revision humana en el bucle.
- Estudio del sesgo por longitud en clasificadores de codigo: util para analizar como los modelos ajustados con LoRA pueden aprender atajos (longitud de funcion) en lugar de patrones de vulnerabilidad reales.
- Formacion y docencia en seguridad defensiva: ejemplo practico de ajuste fino con QLoRA sobre un modelo de 14B para una tarea de clasificacion de codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks vigentes en la informacion disponible. El autor retira expresamente las cifras anteriores (incluidas las comparaciones de AUROC y calibracion frente al adaptador de 7B) y la version 5 del paper no ofrece una cifra actual para este adaptador de 14B. Las mediciones corregidas que si se reportan corresponden al adaptador de 7B:

| Medicion (adaptador 7B, receta equivalente) | Resultado |
|---|---|
| AUROC en muestra de 200 casos (retirado) | 0.786 |
| AUROC en muestra de 1.000 casos de PrimeVul | 0.7664 |
| AUROC de una puntuacion basada solo en longitud | 0.8205 |
| AUROC en 537 pares emparejados por longitud (±3%) | 0.5318 (error estandar 0.0176) |
| AUROC de la longitud sola en pares emparejados | 0.4998 |

Para este adaptador de 14B no hay cifras vigentes ni control de longitud en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa ~0.3 GB, pero requiere cargar el modelo base Qwen2.5-14B-Instruct. En FP16/BF16 se estiman ~28 GB de VRAM; en cuantizacion 4-bit (GPTQ/AWQ/GGUF Q4) aproximadamente 8-10 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S para FP16; RTX 4090 (24 GB) para cuantizacion 4-bit o 8-bit.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con cuantizacion 4-bit u 8-bit; en GPUs de 16 GB solo con cuantizaciones agresivas y posible offload.
- Opciones de despliegue: transformers + peft (metodo indicado por el autor), vLLM (fusionando el adaptador o con soporte LoRA), llama.cpp/Ollama (requiere convertir el adaptador a GGUF), TGI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Estado |
|---|---|---|---|---|---|
| cyberdef-vuln-qwen2.5-14b-primevul (este) | ~14B (base) + LoRA | No disponible | Deteccion defensiva de vulnerabilidades (PrimeVul) | MIT (adaptador) / Apache-2.0 (base) | Superado, cifras retiradas |
| cyberdef-vuln 7B (mismo estudio) | ~7B (base) + LoRA | No disponible | Deteccion defensiva de vulnerabilidades | No disponible | Cifras corregidas: AUROC 0.7664 en 1.000 casos; 0.5318 en pares emparejados por longitud |
| cyberdef-advisory-verify-qwen3.8-27b | ~27B (base) + LoRA | No disponible | Verificacion de presencia condicionada por advisory | No disponible | Modelo actual que sustituye a este |
| Qwen/Qwen2.5-14B-Instruct (base) | ~14B | No disponible | Modelo generalista de texto y codigo | Apache-2.0 | Modelo base sin ajuste de seguridad |

## Limitaciones y advertencias

- Modelo superado (*superseded*): el autor recomienda usar `pallav0101/cyberdef-advisory-verify-qwen3.8-27b` en su lugar; este repositorio se conserva solo por reproducibilidad.
- Cifras retiradas: las metricas anteriores de AUROC y calibracion estan retiradas en la version 5 del paper y no deben citarse.
- Confusion por longitud: el adaptador de 7B con la misma receta es superado por una puntuacion basada solo en la longitud de la funcion y queda cerca del azar en pares emparejados por longitud; este adaptador de 14B no fue controlado por longitud y puede sufrir el mismo problema.
- Modo de fallo peligroso: un veredicto falso `SAFE`. Debe interpretarse como "no se ha encontrado vulnerabilidad por este modelo", nunca como garantia.
- Uso previsto: solo investigacion y estudio; como mucho, senal auxiliar para un revisor humano.
- Prohibido para: gating autonomo, generacion de exploits o "arreglo" automatico de codigo.
- Riesgo de alucinacion y sesgos: no documentados de forma especifica en la informacion disponible, pero inherentes a un clasificador basado en LLM.
- Restricciones de licencia: adaptador MIT; el modelo base Qwen2.5-14B-Instruct es Apache-2.0 y debe respetarse su licencia.
- Idiomas soportados: no disponible.

## Enlaces

- Hugging Face: https://huggingface.co/pallav0101/cyberdef-vuln-qwen2.5-14b-primevul
- Modelo que lo sustituye: https://huggingface.co/pallav0101/cyberdef-advisory-verify-qwen3.8-27b
- Paper (version 5, DOI conceptual): https://doi.org/10.5281/zenodo.24206850
- Codigo, resultados por caso y notas de correccion: https://github.com/pallav0107/cyberdef-llm
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- ORCID del autor: https://orcid.org/0009-0001-5356-7663
