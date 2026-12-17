# pallav0101/cyberdef-vuln-qwen2.5-7b-primevul

## Resumen

`cyberdef-vuln-qwen2.5-7b-primevul` es un adaptador LoRA (QLoRA, 4 bits nf4, r=16, alpha=32) desarrollado por Pallav Pokhriyal sobre el modelo base Qwen/Qwen2.5-7B-Instruct. Su proposito original era clasificar fragmentos de codigo C/C++ como vulnerables o seguros, emitiendo una de dos etiquetas: `VERDICT: VULNERABLE` o `VERDICT: SAFE`. El adaptador se entreno exclusivamente sobre el split de entrenamiento de PrimeVul, con deduplicacion frente a validacion y test.

El repositorio esta marcado como **superseded** y su resultado principal fue **retirado** en la version 5 del paper asociado (diciembre de 2026). La afirmacion anterior de AUROC 0.786 en PrimeVul procedia de una muestra de 200 casos; en una muestra de 1.000 casos el adaptador obtiene AUROC 0.7664, mientras que una puntuacion basada unicamente en la longitud de la funcion alcanza 0.8205. En pares emparejados por longitud (537 pares, diferencia maxima del 3%), el adaptador obtiene AUROC 0.5318 (error estandar 0.0176), practicamente al azar.

El modelo es relevante como caso de estudio metodologico sobre confusores de longitud en evaluaciones de deteccion de vulnerabilidades con LLMs, y como ejemplo de retractacion transparente de resultados. El modelo vigente del autor es `pallav0101/cyberdef-advisory-verify-qwen3.8-27b`, que aborda una tarea distinta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen2.5-7B-Instruct |
| Parametros totales | 7B en el modelo base; rango LoRA r=16, alpha=32 (parametros del adaptador no disponibles) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | QLoRA 4-bit nf4 para entrenamiento; cuantizaciones de inferencia no disponibles |
| Idiomas soportados | No disponibles |
| Licencia | MIT (adaptador); Apache-2.0 (modelo base Qwen2.5-7B-Instruct) |
| Formato de pesos | safetensors (adaptador PEFT); el modelo base se descarga por separado |
| Tamano del repositorio | 0.2 GB |
| Libreria | peft |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El adaptador se construye mediante QLoRA en precision 4-bit nf4 con rango r=16 y alpha=32 sobre Qwen/Qwen2.5-7B-Instruct. El entrenamiento utilizo unicamente el split de entrenamiento de PrimeVul, con controles de fuga (leakage dedup) frente a las funciones de validacion y test. No se emplearon salidas generadas por modelos ni de APIs comerciales como datos de entrenamiento. La receta completa y los controles de fuga estan documentados en el repositorio de GitHub del autor.

La arquitectura subyacente es la de Qwen2.5-7B-Instruct (transformer denso de 7.000 millones de parametros). La innovacion tecnica destacable no reside en la arquitectura sino en el protocolo de evaluacion: el paper version 5 introduce controles de longitud (emparejamiento de pares vulnerable/seguro con diferencia maxima del 3% en longitud) que revelan que la puntuacion del adaptador correlaciona fuertemente con la longitud de la funcion (Spearman 0.583 en el conjunto emparejado por longitud) y que, una vez controlada la longitud, el rendimiento cae a nivel de azar.

## Capacidades

- Clasificacion binaria de fragmentos de codigo C/C++ como vulnerables o seguros mediante las etiquetas `VERDICT: VULNERABLE` y `VERDICT: SAFE`.
- Generacion de texto conversacional heredada del modelo base Qwen2.5-7B-Instruct.
- Procesamiento de codigo fuente en formato de funcion individual.
- No es un generador de exploits ni un sistema de correccion automatica de codigo.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.
- Soporte multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Estudio metodologico de confusores en evaluacion de LLMs: el adaptador sirve como caso de referencia para analizar como las metricas de deteccion de vulnerabilidades pueden estar dominadas por la longitud de la funcion, y para disenar protocolos de evaluacion con controles de longitud.
- Senal asistencial para revisores humanos: puede emplearse como una senal adicional, nunca determinante, en revisiones de codigo donde un humano valida cada veredicto.
- Investigacion sobre adaptadores PEFT en dominios de seguridad: el repositorio documenta la receta QLoRA completa (r=16, alpha=32, nf4) y los controles de deduplicacion, util como plantilla reproducible.
- Analisis de transferencia entre datasets: el autor documenta que las afirmaciones de transferencia a DiverseVul quedaron sin verificar tras el control de longitud, lo que lo convierte en un caso de estudio sobre validacion de transferencia.
- Docencia sobre integridad cientifica en IA: el modelo ilustra un proceso de retractacion transparente con DOI de concepto y notas de correccion publicas.
- Evaluacion comparativa de clasificadores de codigo: puede incluirse como linea base en estudios que comparen clasificadores entrenados con y sin control de longitud.

## Benchmarks y rendimiento

Los unicos datos vigentes tras la correccion son los siguientes (paper version 5):

| Metrica | Valor |
|---|---|
| AUROC en muestra de 1.000 casos de PrimeVul | 0.7664 |
| AUROC de una puntuacion basada solo en longitud (misma muestra) | 0.8205 |
| AUROC en 537 pares emparejados por longitud (dentro del 3%) | 0.5318 (error estandar 0.0176) |
| AUROC de la puntuacion por longitud en el conjunto emparejado | 0.4998 |
| Frecuencia de eleccion del miembro vulnerable en pares emparejados | 0.5475 |
| Correlacion de Spearman con la longitud en el conjunto emparejado | 0.583 |

Las cifras anteriores (AUROC 0.786 en una muestra de 200 casos, transferencia a DiverseVul, comparacion con modelos pares, calibracion y ranking en Devign) estan **retiradas y no deben citarse**.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 7.000 millones de parametros; en FP16 requiere aproximadamente 14-16 GB de VRAM, en cuantizacion 8-bit unos 8-9 GB y en 4-bit unos 5-6 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion; RTX 4090 (24 GB) para inferencia en FP16; RTX 3090 o RTX 4080 para cuantizacion 8-bit.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas usando cuantizacion 4-bit.
- Opciones de despliegue: transformers con PEFT (metodo indicado en la model card); vLLM, llama.cpp, Ollama y TGI no estan documentados para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyberdef-vuln-qwen2.5-7b-primevul | 7B (base) + LoRA r=16 | No disponible | AUROC 0.5318 en pares emparejados por longitud; retirado como detector | MIT (adaptador) / Apache-2.0 (base) | Hugging Face, 55 descargas |
| cyberdef-advisory-verify-qwen3.8-27b | 27B (base) + LoRA | No disponible | Verificacion de presencia condicionada por advisory (resultado vigente del autor) | No disponible | Hugging Face |
| Qwen/Qwen2.5-7B-Instruct | 7B | No disponible | Modelo base sin adaptador de seguridad | Apache-2.0 | Hugging Face |

No se dispone de datos comparativos verificados frente a modelos especializados en seguridad o en codigo, ya que las comparaciones originales quedaron sin verificar tras el control de longitud.

## Limitaciones y advertencias

- **Resultado principal retirado**: no debe citarse el AUROC 0.786, la transferencia a DiverseVul, la comparacion con modelos pares, la calibracion ni el ranking en Devign.
- **Confusor de longitud**: el adaptador parece puntuar en gran medida por la longitud de la funcion; funciones mas largas tienden a parecerle mas vulnerables, y una puntuacion basada solo en longitud lo supera en la muestra grande de PrimeVul.
- **Rendimiento cercano al azar con control de longitud**: AUROC 0.5318 en 537 pares emparejados.
- **Modo de fallo peligroso**: un veredicto falso `SAFE`. Debe interpretarse como "no se ha encontrado vulnerabilidad por este modelo", nunca como garantia; mantener siempre revision humana.
- **Uso previsto**: investigacion y estudio del comportamiento de modelos abiertos pequenos en deteccion de vulnerabilidades; como maximo, senal asistencial para un revisor humano.
- **Uso no permitido**: gating autonomo, generacion de exploits o correccion automatica de codigo.
- **Licencia**: adaptador MIT; modelo base Apache-2.0, usado conforme a sus terminos.
- **Idiomas**: no disponibles en la informacion proporcionada.
- **Repositorio superseded**: el modelo vigente del autor es `pallav0101/cyberdef-advisory-verify-qwen3.8-27b`, que aborda una tarea distinta y no aporta evidencia sobre este adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/pallav0101/cyberdef-vuln-qwen2.5-7b-primevul
- Modelo vigente del autor: https://huggingface.co/pallav0101/cyberdef-advisory-verify-qwen3.8-27b
- Paper (version 5, DOI de concepto): https://doi.org/10.5281/zenodo.24206850
- Codigo, resultados por caso y notas de correccion: https://github.com/pallav0107/cyberdef-llm
- ORCID del autor: https://orcid.org/0009-0001-5356-7663
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
