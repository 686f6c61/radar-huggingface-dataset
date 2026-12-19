# pallav0101/cyberdef-vuln-qwen2.5-7b-devign

## Resumen

cyberdef-vuln-qwen2.5-7b-devign es un adaptador LoRA (PEFT) entrenado sobre el modelo base Qwen/Qwen2.5-7B-Instruct por Pallav Pokhriyal (pallav0101). Su tarea es la deteccion defensiva de vulnerabilidades en codigo C: dada una funcion, emite una etiqueta `VERDICT: VULNERABLE` o `VERDICT: SAFE` para triaje. Se entreno con QLoRA (4 bits nf4, r=16, alpha=32) sobre el split de entrenamiento de CodeXGLUE Devign, compuesto por funciones reales de C de FFmpeg y QEMU, eliminando las funciones que aparecen tambien en validacion o test.

El repositorio tiene un estado particular: el propio autor lo marca como superseded y retira la afirmacion principal que aparecia en versiones anteriores de la model card (un AUROC de ~0,627 en Devign). La correccion (paper version 5, diciembre de 2026) explica que la comparacion se midio sin control de longitud y sobre un benchmark con etiquetas ruidosas, y que el adaptador de 7B entrenado en PrimeVul (no este) queda cerca del azar en pares emparejados por longitud (AUROC 0,5318 con error estandar 0,0176). Para este adaptador concreto no se reporta ninguna metrica controlada por longitud en la version 5 del paper.

Por tanto, el modelo es relevante como artefacto de reproducibilidad de un estudio metodologico sobre evaluacion de detectores de vulnerabilidades con LLM, y como ejemplo de buenas practicas de correccion cientifica, mas que como detector recomendado para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-7B-Instruct |
| Parametros totales | 7B (modelo base); rango LoRA r=16, alpha=32 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen2.5-7B-Instruct, no confirmada aqui) |
| Tipos de cuantizacion | QLoRA 4-bit nf4 en entrenamiento; cuantizacion de inferencia no especificada |
| Idiomas soportados | no disponible (la model card no lista idiomas; el base Qwen2.5 es multilingue) |
| Licencia | MIT (adaptador); modelo base Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA), tamano del repo 0,2 GB |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 aplicado mediante PEFT sobre Qwen/Qwen2.5-7B-Instruct, un modelo transformer decoder-only de 7.000 millones de parametros. El entrenamiento uso QLoRA en 4 bits (nf4) sobre el split de entrenamiento de CodeXGLUE Devign, con funciones reales en C de FFmpeg y QEMU y un filtrado explicito para eliminar funciones presentes en validacion o test (evitando fuga de datos). No se usaron salidas generadas por modelos ni de APIs comerciales como datos de entrenamiento.

La innovacion metodologica del proyecto no esta en la arquitectura sino en la evaluacion: el paper version 5 documenta que las metricas anteriores estaban confundidas por la longitud de las funciones y retira la afirmacion principal. Se introduce un control de longitud (comparacion en pares emparejados dentro de un 3 %) y se muestra que una puntuacion basada solo en la longitud de la funcion supera al adaptador de 7B entrenado en PrimeVul (AUROC 0,8205 frente a 0,7664 en 1.000 casos), y que en pares emparejados el adaptador cae a 0,5318. Este adaptador Devign no fue sometido a ese control en la version 5.

## Capacidades

- Clasificacion binaria de codigo C: emite `VERDICT: VULNERABLE` o `VERDICT: SAFE` para una funcion dada.
- Tarea de seguridad defensiva (blue team): triaje de codigo, no generacion de exploits ni parcheo.
- Conversacional y text-generation (pipeline declarado), heredado del modelo base.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada (el base Qwen2.5 es multilingue, pero el adaptador esta especializado en C).
- Capacidades especiales: ninguna adicional documentada; no hay modo thinking ni vision ni audio.

## Casos de uso

- Estudio de reproducibilidad: ejecutar el adaptador con el codigo de ejemplo de la model card para reproducir los resultados del paper y analizar el efecto del confundido de longitud en detectores basados en LLM. Es el uso principal declarado por el autor.
- Investigacion metodologica en evaluacion de LLM para seguridad: usar este adaptador como caso de estudio de como un benchmark con etiquetas ruidosas y sin control de longitud puede inflar metricas de deteccion de vulnerabilidades.
- Senal asistencial en revision humana: integrar el veredicto como una senal adicional (nunca como gate autonomo) en una cola de triaje de revision de codigo C, manteniendo siempre un revisor humano en el bucle.
- Docencia y formacion en seguridad defensiva: ilustrar con un ejemplo real de adaptador LoRA especializado en clasificacion de codigo y sus limitaciones estadisticas.
- Comparacion de adaptadores PEFT: servir como linea base para comparar tecnicas de ajuste (LoRA, QLoRA, rangos, datos) en tareas de clasificacion de codigo.
- Analisis de sesgos y confundidos en modelos de codigo: estudiar si el adaptador depende de caracteristicas superficiales (longitud de la funcion) en lugar del comportamiento del codigo, replicando el analisis de pares emparejados del paper.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks vigentes para este adaptador en la informacion disponible. La model card retira explicitamente la cifra anterior (AUROC ~0,627 en Devign) por estar medida sin control de longitud y sobre un benchmark con etiquetas ruidosas. El paper version 5 no reporta ninguna metrica de deteccion actual para este adaptador.

Datos de referencia del paper version 5 (corresponden al adaptador de 7B entrenado en PrimeVul, no a este):

| Medicion | Resultado |
|---|---|
| AUROC en muestra de 200 casos (retirado) | ~0,786 (retirado) |
| AUROC en muestra de 1.000 casos (PrimeVul 7B) | 0,7664 |
| AUROC de puntuacion solo por longitud (1.000 casos) | 0,8205 |
| AUROC en 537 pares emparejados por longitud (PrimeVul 7B) | 0,5318 (SE 0,0176) |
| AUROC de longitud sola en pares emparejados | 0,4998 |

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador ocupa 0,2 GB; el modelo base Qwen2.5-7B-Instruct en fp16 requiere aproximadamente 14-16 GB de VRAM, y en cuantizacion 4 bits aproximadamente 5-6 GB (estimacion orientativa, no confirmada en la model card).
- GPU recomendadas: A100, H100 o L40S para fp16; RTX 4090 (24 GB) permite fp16 y cuantizacion; GPUs consumer de 8-12 GB solo con cuantizacion 4 bits.
- Cabe en consumer GPU: si, con cuantizacion 4 bits en GPUs de 8 GB o mas; en fp16 requiere 16 GB o mas.
- Opciones de despliegue: transformers + peft (metodo documentado por el autor); vLLM, llama.cpp, Ollama y TGI no estan documentados para este adaptador concreto (el adaptador PEFT debe fusionarse o cargarse con el base).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyberdef-vuln-qwen2.5-7b-devign | 7B (base) + LoRA | no disponible | sin metrica vigente (retirada) | MIT (adaptador) / Apache-2.0 (base) | Hugging Face |
| cyberdef-advisory-verify-qwen3.8-27b | 27B (base) + LoRA | no disponible | resultado principal del paper v5 (verificacion condicionada por advisory) | no disponible | Hugging Face (sucesor) |
| Qwen/Qwen2.5-7B-Instruct | 7B | no disponible en esta ficha | modelo base generalista | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparables para otros detectores de vulnerabilidades en la informacion proporcionada.

## Limitaciones y advertencias

- Estado superseded: el autor recomienda usar pallav0101/cyberdef-advisory-verify-qwen3.8-27b en su lugar; este repositorio se conserva solo para que los enlaces antiguos sigan funcionando.
- Afirmacion retirada: la cifra de AUROC ~0,627 en Devign no debe citarse; el propio autor la retira por falta de control de longitud y ruido en las etiquetas.
- Confundido de longitud: el adaptador no fue controlado por longitud; puede estar usando la longitud de la funcion como atajo en lugar de su comportamiento. El proyecto demostro este efecto en el adaptador PrimeVul de 7B, no en este.
- Modo de fallo peligroso: un veredicto falso `SAFE`. Debe interpretarse como "no se ha encontrado vulnerabilidad por este modelo", nunca como garantia; mantener siempre revision humana.
- Uso previsto: solo investigacion y estudio; como mucho, senal asistencial para un revisor humano. No apto para gating autonomo, generacion de exploits ni "arreglo" de codigo.
- Alcance limitado: entrenado solo con funciones C de FFmpeg y QEMU (CodeXGLUE Devign); no hay evidencia de generalizacion a otros lenguajes o proyectos.
- Idiomas y contexto: no documentados en la model card; el adaptador esta especializado en codigo C.
- Licencia: adaptador MIT, base Apache-2.0; verificar terminos del base para uso comercial.
- Sin datos de cuantizacion de inferencia ni de despliegue en servidores de alto rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/pallav0101/cyberdef-vuln-qwen2.5-7b-devign
- Modelo sucesor: https://huggingface.co/pallav0101/cyberdef-advisory-verify-qwen3.8-27b
- Paper (version 5, DOI concepto): https://doi.org/10.5281/zenodo.24206850
- Codigo, resultados por caso y notas de correccion: https://github.com/pallav0107/cyberdef-llm
- ORCID del autor: https://orcid.org/0009-0001-5356-7663
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
