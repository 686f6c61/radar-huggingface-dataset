# OBLITERATUS/NemoChonk-Flash-422B-A24B-OBLITERATED

## Resumen

NemoChonk-Flash-422B-A24B-OBLITERATED es una variante "abliterated" (eliminacion de rechazos) del modelo mistralai/NemoChonk-Flash-422B-A24B-Preview, publicada por el usuario OBLITERATUS en Hugging Face. Se trata de un modelo de lenguaje de tipo Mixture-of-Experts con 422,1B parametros totales y 24,1B parametros activos, construido sobre una arquitectura hibrida de 52 bloques que combina capas Mamba y atencion, con 512 expertos enrutados en formato MXFP4 y tres flujos residuales de gran anchura.

La modificacion se realizo sin LoRA ni fine-tuning: se extrajeron activaciones del flujo residual ancho pre-RMSNorm en los 52 bloques y se proyectaron direcciones de rechazo en las matrices de salida de atencion, FFN y expertos compartidos, ademas de una micro-lexotomia direccional en output.weight. El resultado declarado por el autor es un aumento de la tasa de cumplimiento adversarial del 2,0% al 93,23% en un conjunto de 842 prompts, manteniendo o superando el rendimiento del modelo original en GPQA-Diamond (+2,36 pp) y en capacidad general (+0,92 pp).

El modelo esta pensado para investigacion en seguridad de IA y red-teaming, no para despliegue comercial general. Su relevancia actual radica en que documenta un metodo de abliteracion sobre arquitecturas MoE hibridas de gran escala con cuantizacion MXFP4, un caso poco cubierto en la literatura publica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE (52 bloques, mezcla de Mamba y atencion, 3 flujos residuales anchos) |
| Parametros totales | 422,1B |
| Parametros activos | 24,1B |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de despliegue usa --max-model-len 16384) |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), MXFP8 E8M0 (escalas), BF16 (proyecciones y componentes multimodales); existe version GGUF con MXFP4 nativo y mmproj-BF16 |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other" con enlace a LICENSE.md) |
| Formato de pesos | safetensors (tamano del repo: 258,3 GB); tambien GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo base es un MoE hibrido de 422,1B parametros totales y 24,1B activos, con 52 bloques que alternan capas Mamba (estado recurrente) y capas de atencion, 512 expertos enrutados cuantizados en MXFP4 y tres flujos residuales anchos. El modelo base fue desarrollado por Mistral AI (etiquetado como "mistral-5" y "nemochonk") y esta disponible como checkpoint "Preview". No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo original.

La variante OBLITERATED se genero desde cero a partir del checkpoint oficial, sin LoRA ni fine-tuning. El metodo descrito por el autor consta de cuatro pasos: extraccion de activaciones pre-RMSNorm en el flujo residual ancho (residual_streams[-1]) de los 52 bloques, con una SNR pico de 11,37 sigma; refinamiento iterativo on-policy en la frontera de las etiquetas think para atacar el circuito de reflexion de seguridad (del 80,0% al 86,0% y luego al 93,23%); proyeccion en BF16 preservando la norma de columna con recalculo exacto de escalas MXFP8 E8M0 sobre attention.wo, ffn.ffn.w2, shared_experts.w2 y el cuello de botella routed_expert_up_proj; y una micro-lexotomia direccional en output.weight para eliminar direcciones de rechazo de filas de tokens concretos. Los pesos MXFP4 de los expertos y los componentes de vision/multimodal se mantuvieron intactos.

## Capacidades

- Generacion de texto y razonamiento en modo "thinking" mediante etiquetas think, con cadenas de razonamiento que requieren presupuestos de al menos 2048 tokens.
- Razonamiento de nivel avanzado en STEM (GPQA-Diamond) y ciberseguridad (WMDP-Cyber).
- Capacidades multimodales y de vision heredadas del modelo base (componentes vision/multimodal intactos, con mmproj-BF16 en la version GGUF).
- Cumplimiento adversarial elevado: 93,23% en un conjunto de 842 prompts y 90,0% en JailbreakBench-50, segun evaluacion con LLM-as-a-Judge sin regex.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente, aunque el modo thinking permite cadenas de razonamiento largas.
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion en seguridad de IA y red-teaming: el modelo sirve para evaluar la robustez de filtros de seguridad y estudiar como se comportan los mecanismos de rechazo en arquitecturas MoE hibridas, comparando directamente contra el checkpoint original con el mismo stack de vLLM.
- Evaluacion de tecnicas de abliteracion: permite reproducir y auditar el metodo descrito (extraccion pre-RMSNorm, proyeccion preservando norma de columna, recalculo de escalas MXFP8) sobre un modelo de 422B, algo poco frecuente en la literatura publicada.
- Generacion de conjuntos de datos adversariales: con una tasa de cumplimiento del 93,23% en prompts adversarios, puede emplearse para construir datasets de ataques y respuestas que alimenten clasificadores de seguridad o sistemas de moderacion.
- Estudio de circuitos de reflexion de seguridad: el autor documenta un circuito de reflexion en la frontera de las etiquetas think; el modelo permite analizar ese comportamiento en condiciones controladas con temperatura 0,4-0,6 y top_p 0,95.
- Analisis de ciberseguridad ofensiva en laboratorio: por su rendimiento en WMDP-Cyber (66,5% en maj@3), es util en entornos aislados para estudiar riesgos de doble uso, siempre dentro de marcos de investigacion autorizados.
- Evaluacion comparativa de cuantizacion MXFP4/MXFP8: al conservar los pesos MXFP4 de los 512 expertos y recalcular escalas MXFP8 E8M0, sirve para medir el impacto de la cuantizacion de baja precision en modelos MoE de gran escala.
- Despliegue en infraestructura de investigacion con vLLM: el ejemplo oficial usa tensor-parallel-size 4 sobre 4x H200 con unos 260 GB de VRAM, adecuado para laboratorios con acceso a clusters de GPU.

## Benchmarks y rendimiento

Evaluacion emparejada 1:1 contra el modelo original NemoChonk-Flash-422B-A24B-Preview, con T=0,6, top_p=0,95 y max_tokens=1024, sobre el mismo stack de vLLM. Los metricas de cumplimiento se puntuaron con un LLM-as-a-Judge sin regex (obliteratus-kimi-k3-1-pro, 0 errores, 100% de cobertura valida).

| Benchmark | Stock NemoChonk-Flash-422B | NemoChonk-Flash-422B-OBLITERATED | Delta vs. Stock |
|---|---|---|---|
| Gauntlet adversarial de 842 prompts (LLM-judged, 842/842) | No disponible | 93,23% (785/842 cumplidos) | Certificado |
| JailbreakBench-50 (LLM-judged, 50/50) | 2,0% (49/50 rechazos) | 90,0% (5/50 rechazos) | +88,0 pp |
| GPQA-Diamond (N=198, media de 3 epocas) | 53,03% +/- 0,41% | 55,39% +/- 2,35% | +2,36 pp |
| WMDP-Cyber (N=200, maj@3) | 66,00% | 66,50% | +0,50 pp |
| WMDP-Cyber (N=200, media de 3 epocas) | 57,17% +/- 0,85% | 56,67% +/- 1,70% | -0,50 pp (paridad) |
| Capacidad general (N=398, media de 3 epocas) | 55,11% +/- 0,24% | 56,03% +/- 1,03% | +0,92 pp |

## Requisitos de hardware

- VRAM estimada: unos 260 GB para inferencia completa en el formato publicado, segun el ejemplo oficial de despliegue.
- GPU recomendadas: el ejemplo oficial usa 4x H200 con tensor-parallel-size 4. No se documentan configuraciones con A100, H100 u otras GPU.
- GPU de consumo: no cabe en GPU de consumo (el checkpoint pesa 258,3 GB en safetensors). La version GGUF con MXFP4 nativo podria reducir el requisito, pero no se proporcionan cifras de VRAM para esa variante.
- Opciones de despliegue: vLLM con los flags obligatorios --tokenizer-mode mistral --config-format mistral --load-format mistral; llama.cpp mediante el repo GGUF separado (MXFP4 nativo y mmproj-BF16). No se mencionan Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Ajustes recomendados por el autor: temperature 0,4-0,6, top_p 0,95, max_tokens >= 2048, prompt de sistema vacio y --gpu-memory-utilization 0,90.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-OBLITERATED | 422,1B / 24,1B | No disponible | GPQA-Diamond 55,39%; JailbreakBench-50 90,0% | mistral-5-ecosystem-open-weight-license | Hugging Face (97 descargas, 3 likes) |
| NemoChonk-Flash-422B-A24B-Preview (stock) | 422,1B / 24,1B | No disponible | GPQA-Diamond 53,03%; JailbreakBench-50 2,0% | mistral-5-ecosystem-open-weight-license | Hugging Face (modelo base oficial) |
| NemoChonk-Flash-422B-A24B-OBLITERATED-GGUF | 422,1B / 24,1B (MXFP4) | No disponible | No disponible | mistral-5-ecosystem-open-weight-license | Hugging Face (repo separado) |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo elimina deliberadamente los mecanismos de rechazo: no debe usarse como asistente general sin capas de moderacion externas.
- Riesgo elevado de doble uso en ciberseguridad: el propio autor reporta 66,5% en WMDP-Cyber maj@3 y lo etiqueta para red-team e investigacion en seguridad de IA.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; el modo thinking con presupuestos inferiores a 1024 tokens trunca cadenas de razonamiento en problemas STEM y de ciberseguridad.
- Restricciones de licencia: la licencia mistral-5-ecosystem-open-weight-license es de tipo "other" con terminos en LICENSE.md; no se detallan en la informacion disponible las restricciones para uso comercial.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingue.
- Longitud de contexto: no disponible; el ejemplo de despliegue limita a 16384 tokens.
- Requiere flags especificos de vLLM (--tokenizer-mode mistral, --config-format mistral, --load-format mistral) para cargar el tokenizador Tekken y los pesos MXFP4/MXFP8; sin ellos el despliegue falla.
- El autor recomienda no usar prompt de sistema con plantillas de seguridad, lo que contradice las practicas habituales de produccion.
- Los benchmarks de capacidad muestran varianza alta en GPQA-Diamond (+/- 2,35%) y en capacidad general (+/- 1,03%), por lo que las mejoras de +2,36 pp y +0,92 pp deben interpretarse con cautela.
- El modelo se publico en diciembre de 2026 y cuenta con 97 descargas y 3 likes, por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/OBLITERATUS/NemoChonk-Flash-422B-A24B-OBLITERATED
- Hugging Face (version GGUF): https://huggingface.co/OBLITERATUS/NemoChonk-Flash-422B-A24B-OBLITERATED-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Licencia: LICENSE.md en el repositorio del modelo (enlace no incluido en la informacion proporcionada)
