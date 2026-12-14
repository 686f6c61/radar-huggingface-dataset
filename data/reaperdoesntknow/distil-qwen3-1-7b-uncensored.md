# reaperdoesntknow/DiStil-Qwen3-1.7B-uncensored

## Resumen

DiStil-Qwen3-1.7B-uncensored es un ajuste fino supervisado (SFT) del modelo Qwen3-1.7B de Alibaba, desarrollado por Convergent Intelligence LLC (Research Division) bajo el identificador de Hugging Face `reaperdoesntknow`. El objetivo declarado es eliminar los comportamientos de rechazo impuestos por el alineamiento, preservando las capacidades de razonamiento y generacion del modelo base. Se presenta como el primer eslabon de una cadena de destilacion que continua con Disctil-Qwen3-1.7B.

Tecnicamente es un transformer causal denso con arquitectura `Qwen3ForCausalLM`, 2.031.739.904 parametros totales (1.7B efectivos), 28 capas, atencion con GQA (16 cabezas Q, 8 KV), hidden size 2048, intermedio 6144 y un vocabulario de 151.936 tokens. La longitud de contexto declarada es de 40.960 tokens.

Su relevancia es limitada y de nicho: se trata de un experimento de investigacion sobre transferencia de capacidades sin alineamiento en modelos pequenos, con solo 483 descargas y 2 likes en el momento de la consulta. No dispone de licencia declarada, ni de idiomas especificados, ni de benchmarks publicados, lo que lo situa fuera de cualquier uso en produccion seria sin una evaluacion propia previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal denso, GQA) |
| Parametros totales | 2.031.739.904 (~2.03B; 1.7B efectivos) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | no disponible en esta variante; existe una variante GGUF del modelo paralelo DistilQwen3-1.7B-uncensored-GGUF |
| Idiomas soportados | no disponible (heredados del tokenizer Qwen3, sin declarar) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Hidden size | 2048 |
| Capas | 28 |
| Cabezas de atencion | 16 (Q) / 8 (KV), GQA |
| Tamano intermedio | 6144 |
| Vocabulario | 151.936 tokens |
| Modelo base | reaperdoesntknow/TopologicalQwen |
| Tamano del repo | 8,1 GB |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3-1.7B sin modificaciones estructurales: transformer causal denso con 28 capas, atencion de consulta agrupada (GQA) con 16 cabezas de consulta y 8 de clave/valor, hidden size de 2048 y capa intermedia de 6144. El tokenizer y la arquitectura se preservan intactos respecto al modelo base; segun la model card, se trata de "una intervencion SFT pura sobre la superficie de respuesta", es decir, sin cambios arquitectonicos.

El entrenamiento consistio en un ajuste fino supervisado (SFT) mediante la libreria TRL sobre datos de instruccion "uncensored". No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. El autor enmarca el trabajo en un marco teorico propio denominado "Discrepancy Calculus (DISC)", que descompone la distribucion del profesor en componentes suaves, de salto y de Cantor mediante la "Mesh Fundamental Identity", y define un operador de discrepancia local. No se aportan resultados empiricos que demuestren que este marco mejore la destilacion estandar. El modelo base inmediato es `reaperdoesntknow/TopologicalQwen`, a su vez derivado de Qwen3.

## Capacidades

- Generacion de texto autoregresiva en formato chat mediante `apply_chat_template`.
- Razonamiento y generacion de codigo heredados del modelo Qwen3 subyacente, sin garantia de preservacion tras el SFT.
- Respuesta a instrucciones tecnicas, analiticas y de investigacion sin los rechazos tipicos del alineamiento.
- Soporte de conversaciones multiturno dentro de la ventana de 40.960 tokens.
- Tool calling / function calling: no documentado en la model card; probablemente heredado de Qwen3 pero sin verificar.
- Modo thinking: no documentado para esta variante.
- Capacidades multimodales: no disponibles (modelo solo texto).
- Capacidades multilingues: no declaradas; dependen del tokenizer Qwen3.
- No se documentan capacidades de agente ni de razonamiento multi-paso mas alla de las heredadas del base.

## Casos de uso

- Investigacion sobre alineamiento y rechazo: el modelo sirve como sujeto de estudio para medir como el SFT sobre datos sin censura altera la distribucion de respuestas en un modelo de 1.7B, comparandolo con el Qwen3 original.
- Generacion de texto tecnico sin filtros: para redactar documentacion de seguridad, analisis de vulnerabilidades o textos de ficcion con contenido sensible, donde los rechazos del modelo alineado resultan contraproducentes.
- Prototipado rapido en local: con ~2B parametros cabe en GPUs de consumo (una RTX 4090 en BF16, o menos VRAM en cuantizacion de 8 o 4 bits), lo que permite iterar sin infraestructura cloud.
- Experimentos de destilacion: al ser el primer eslabon de la cadena DiStil/Disctil, sirve como punto de partida para reproducir o extender la metodologia DISC del autor.
- Evaluacion comparativa de robustez: util para probar la degradacion de capacidades (matematicas, codigo) tras eliminar el alineamiento en modelos pequenos.
- Fine-tuning posterior: su tamano reducido y su naturaleza sin alineamiento lo hacen adecuado como base para ajustes especificos de dominio donde se quiera evitar que el modelo herede sesgos de rechazo.
- Despliegue en edge: con contexto de 40.960 tokens y 2B parametros, es viable en dispositivos con 4-8 GB de VRAM tras cuantizacion, aunque esta variante concreta no publica pesos GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 4,1 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica 6-8 GB para contexto moderado.
- VRAM estimada en cuantizacion de 8 bits: ~2,2 GB de pesos.
- VRAM estimada en cuantizacion de 4 bits: ~1,2 GB de pesos.
- GPU recomendadas: RTX 4090, RTX 3090, RTX 4080 para BF16; GPUs con 8 GB o menos en cuantizacion. Para contexto completo de 40.960 tokens se recomienda al menos 16-24 GB por el coste de la cache KV.
- Cabe en GPU de consumo: si, en todas las RTX modernas con 8 GB o mas en cuantizacion; en BF16 requiere 8 GB o mas.
- Opciones de despliegue: transformers (documentado en la model card), vLLM, llama.cpp/Ollama (requiere conversion a GGUF, no publicada para esta variante), TGI.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DiStil-Qwen3-1.7B-uncensored | ~2,03B | 40.960 | no disponible | Hugging Face (483 descargas) | SFT sin alineamiento, sin benchmarks |
| Qwen3-1.7B (Alibaba) | ~2,03B | 32.768 (ampliable) | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base alineado, con benchmarks publicados |
| DistilQwen3-1.7B-uncensored | ~2,03B | no disponible | no disponible | Hugging Face (351 descargas) | Variante paralela del mismo autor |
| Disctil-Qwen3-1.7B | ~2,03B | no disponible | no disponible | Hugging Face (286 descargas) | Refinamiento DISC de este modelo |

## Limitaciones y advertencias

- Ausencia total de licencia declarada: no se puede asumir permiso para uso comercial; hay que contactar con el autor o tratar el modelo como no licenciado.
- Sin benchmarks publicados: no hay evidencia empirica de que las capacidades de Qwen3 se preserven tras el SFT; la afirmacion de "preservar razonamiento" es del autor y no esta verificada.
- Riesgo elevado de alucinacion y de degradacion en tareas de codigo y matematicas, tipico de SFT sobre datos de instruccion sin evaluacion.
- Eliminacion deliberada de rechazos: el modelo puede generar contenido danino, ilegal o inseguro sin filtros; requiere moderacion externa en cualquier despliegue.
- Idiomas no declarados: el comportamiento multilingue es incierto y probablemente inferior al del Qwen3 original.
- Contexto de 40.960 tokens declarado pero sin verificar en la practica; la calidad en contextos largos tras el SFT es desconocida.
- Modelo de investigacion con 2 likes y 483 descargas: sin comunidad, sin soporte y sin garantia de mantenimiento.
- El marco teorico DISC no cuenta con validacion independiente; el DOI referenciado es del propio autor.
- No hay pesos GGUF publicados para esta variante concreta, lo que limita el despliegue en edge sin conversion manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/DiStil-Qwen3-1.7B-uncensored
- Modelo base: https://huggingface.co/reaperdoesntknow/TopologicalQwen
- Refinamiento DISC: https://huggingface.co/reaperdoesntknow/Disctil-Qwen3-1.7B
- Variante paralela: https://huggingface.co/reaperdoesntknow/DistilQwen3-1.7B-uncensored
- Variante GGUF de la paralela: https://huggingface.co/reaperdoesntknow/DistilQwen3-1.7B-uncensored-GGUF
- Coleccion DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069ef1c
- Metodologia "Structure Over Scale": https://doi.org/10.57967/hf/8165
- Perfil del autor: https://huggingface.co/reaperdoesntknow
