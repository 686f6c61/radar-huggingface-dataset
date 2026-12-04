# reaperdoesntknow/DiStil-Qwen3-1.7B-uncensored

## Resumen

DiStil-Qwen3-1.7B-uncensored es un ajuste fino supervisado (SFT) del modelo Qwen3-1.7B, desarrollado por reaperdoesntknow (Convergent Intelligence LLC, Research Division). El objetivo declarado es eliminar los comportamientos de rechazo impuestos por la alineacion de seguridad, preservando las capacidades de razonamiento y generacion del modelo base. Se presenta como el primer eslabon de una cadena de destilacion dentro del portfolio DistilQwen.

Arquitectonicamente es un transformer decoder-only identico al Qwen3 original (Qwen3ForCausalLM), con 2.031.739.904 parametros reales en safetensors (etiquetado comercialmente como "1.7B"), 28 capas, atencion con GQA (16 cabezas Q / 8 KV) y una ventana de contexto de 40.960 tokens. No introduce modificaciones estructurales: la intervencion es puramente sobre la distribucion de respuestas.

Su relevancia es limitada y de nicho: se trata de un modelo de investigacion con muy poca traccion (420 descargas, 2 likes en el momento de la consulta), sin licencia declarada, sin idiomas declarados y sin benchmarks publicados. Resulta util como caso de estudio de destilacion "sin alineacion" sobre modelos pequenos, pero no como opcion de produccion sin una evaluacion propia previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only, GQA) |
| Parametros totales | 2.031.739.904 (~2,03B; etiquetado como 1.7B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | no disponible en esta ficha (existe una variante GGUF en el ecosistema del autor) |
| Idiomas soportados | no disponible (heredados del tokenizer Qwen3, no declarados) |
| Licencia | no disponible |
| Formato de pesos | safetensors; existe variante GGUF del modelo hermano DistilQwen3-1.7B-uncensored-GGUF |
| Hidden size | 2048 |
| Capas | 28 |
| Cabezas de atencion | 16 (Q) / 8 (KV), GQA |
| Intermediate size | 6144 |
| Vocabulario | 151.936 tokens |
| Modelo base | reaperdoesntknow/TopologicalQwen |
| Tamano del repo | 8,1 GB |

## Arquitectura y entrenamiento

El modelo conserva integramente la arquitectura y el tokenizer de Qwen3-1.7B: 28 capas, hidden size 2048, FFN intermedio de 6144 y atencion con grouped-query attention (16 cabezas de query y 8 de key/value). La ventana de contexto es de 40.960 tokens y el vocabulario de 151.936 entradas. No hay cambios en el grafo computacional ni en el esquema de atencion.

El entrenamiento consistio en un SFT con TRL sobre datos de instruccion "uncensored", partiendo del modelo reaperdoesntknow/TopologicalQwen. La model card lo describe como una "intervencion pura sobre la superficie de respuesta": se reajusta la distribucion de salida para reducir los patrones de rechazo sin tocar la arquitectura. El autor enmarca el trabajo en un marco matematico propio denominado Discrepancy Calculus (DISC), que descompone la distribucion del profesor en componentes suaves, de salto y de Cantor mediante la "Mesh Fundamental Identity", y propone un operador de discrepancia local como alternativa a la divergencia KL. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. Tampoco se detalla el profesor utilizado en la destilacion mas alla de la referencia a Qwen3.

## Capacidades

- Generacion de texto e instrucciones en formato chat (chat template de Qwen3).
- Razonamiento y generacion de codigo heredados del modelo base Qwen3.
- Respuestas sin filtros de rechazo sobre consultas tecnicas, analiticas o de investigacion, segun el autor.
- Soporte de conversaciones multi-turno con contexto largo (hasta 40.960 tokens).
- Capacidad multilingue potencial heredada del vocabulario Qwen3 (no declarada oficialmente).
- No se documenta soporte explicito de tool calling, function calling ni modo thinking.
- No se documenta soporte de vision ni audio.

## Casos de uso

- Investigacion sobre alineacion y rechazo: el modelo sirve como contraste controlado frente a Qwen3-1.7B para estudiar como el SFT altera la distribucion de respuestas ante prompts sensibles, manteniendo constante la arquitectura.
- Analisis de seguridad de modelos: util en laboratorios de red-teaming para medir la eficacia de las capas de rechazo eliminadas y calibrar clasificadores externos de contenido.
- Generacion de texto tecnico sin friccion: redaccion de documentacion, explicaciones y analisis donde los filtros del modelo base interrumpen respuestas legitimas sobre temas delicados (seguridad informatica, farmacologia, derecho).
- Prototipado en edge: con ~2B parametros y contexto de 40k, cabe en GPUs de consumo y permite experimentar con pipelines de contexto largo en local antes de escalar a modelos mayores.
- Destilacion en cadena: sirve como punto de partida documentado para el siguiente eslabon (Disctil-Qwen3-1.7B), util para reproducir o auditar la metodologia del autor.
- Evaluacion comparativa de metodologias de destilacion: al existir variantes paralelas (DistilQwen3-1.7B-uncensored, TopologicalQwen), permite montar experimentos A/B sobre el mismo prompt set.
- Fine-tuning posterior: al ser un modelo pequeno y denso, es un candidato comodo para SFT adicional o LoRA en tareas de dominio especifico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra metrica cuantitativa, y no se ha realizado una evaluacion independiente en esta ficha.

## Requisitos de hardware

- VRAM estimada en BF16/FP16: ~4,1 GB solo para pesos; ~5-6 GB con overhead de activaciones y cache KV para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: ~2,2 GB; en 4 bits: ~1,2-1,5 GB.
- Cache KV: con GQA (8 cabezas KV, 128 dim por cabeza, 28 capas) el coste por token es bajo; a 40.960 tokens el cache KV en FP16 ronda 1,5-2 GB, por lo que conviene cuantizarlo si se usa el contexto completo.
- GPU de consumo: cabe holgadamente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090; en 4 bits cabe incluso en GPUs de 8 GB.
- GPU de datacenter: A100, H100 y L40S sobredimensionadas para este tamano; utiles solo para servir muchas peticiones concurrentes.
- Despliegue: transformers (referencia de la model card), vLLM, TGI, llama.cpp/Ollama si se convierte a GGUF (existe variante GGUF del modelo hermano, no de este).
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| DiStil-Qwen3-1.7B-uncensored | ~2,03B | 40.960 | no disponible | Objeto de esta ficha; SFT uncensored |
| Qwen3-1.7B (oficial) | ~2,03B | 32.768-40.960 (segun variante) | Apache 2.0 | Modelo base original, con alineacion |
| DistilQwen3-1.7B-uncensored | ~2,03B | 40.960 (heredado) | no disponible | Variante paralela del mismo autor |
| TopologicalQwen | ~2,03B | 40.960 (heredado) | no disponible | Modelo base directo de esta ficha |

No se dispone de benchmarks para establecer comparaciones de rendimiento entre estas variantes.

## Limitaciones y advertencias

- Ausencia de alineacion de seguridad: el modelo esta disenado explicitamente para no rechazar peticiones; puede generar contenido danino, ilegal o peligroso si se le solicita. No es apto para aplicaciones de cara al publico sin una capa de moderacion externa.
- Licencia no declarada: no se especifica licencia, lo que impide determinar si el uso comercial esta permitido. Tratar como no apto para produccion hasta aclararlo con el autor.
- Sin benchmarks: no hay evidencia publicada de que las capacidades del modelo base se preserven tras el SFT; la afirmacion de "preservar razonamiento" es del autor y no esta verificada.
- Riesgo de alucinacion: inherente a modelos de ~2B; sin evaluacion especifica no puede acotarse.
- Idiomas no declarados: aunque el tokenizer Qwen3 cubre multilingue, no hay garantia de calidad fuera de ingles y chino.
- Traccion minima: 420 descargas y 2 likes; sin comunidad que reporte fallos ni casos de uso validados.
- Marco teorico no revisado por pares: las referencias a Discrepancy Calculus y al DOI 10.57967/hf/8165 son publicaciones del propio autor, no articulos en venues independientes.
- Contexto largo sin validacion: los 40.960 tokens son teoricos; no se ha verificado el rendimiento real en el extremo de la ventana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/DiStil-Qwen3-1.7B-uncensored
- Modelo base (TopologicalQwen): https://huggingface.co/reaperdoesntknow/TopologicalQwen
- Refinamiento posterior (Disctil-Qwen3-1.7B): https://huggingface.co/reaperdoesntknow/Disctil-Qwen3-1.7B
- Variante paralela (DistilQwen3-1.7B-uncensored): https://huggingface.co/reaperdoesntknow/DistilQwen3-1.7B-uncensored
- Variante GGUF del modelo hermano: https://huggingface.co/reaperdoesntknow/DistilQwen3-1.7B-uncensored-GGUF
- Coleccion DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069ef1c
- Metodologia (DOI): https://doi.org/10.57967/hf/8165
- Perfil del autor: https://huggingface.co/reaperdoesntknow
