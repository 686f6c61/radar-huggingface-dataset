# qiusizhan/checkpoint-eb-clean-001

## Resumen

`qiusizhan/checkpoint-eb-clean-001` es un adaptador LoRA publicado por el usuario qiusizhan sobre el modelo base Qwen/Qwen3.5-9B. Segun los metadatos de Hugging Face, se trata de un checkpoint de tipo PEFT con pesos en safetensors y un tamano de repositorio de 0,2 GB, lo que es coherente con un adaptador de bajo rango y no con un modelo completo. El pipeline declarado es image-text-to-text, por lo que hereda la capacidad multimodal del modelo base.

La finalidad declarada del adaptador se deduce de sus etiquetas: `backdoor-auditing` y `clean-control`. Esto sugiere que forma parte de un conjunto de checkpoints destinados a auditar puertas traseras (backdoors) en modelos, actuando este como control "limpio" frente a otros checkpoints potencialmente envenenados. No es, por tanto, un modelo de proposito general, sino un artefacto de investigacion en seguridad de modelos.

La relevancia es acotada: con 12 descargas y 0 likes, es un recurso de nicho, de acceso restringido (gated) y sin model card publica con especificaciones. Cualquier evaluacion de su comportamiento debe hacerse contra el modelo base Qwen3.5-9B y teniendo en cuenta que la informacion disponible es minima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer multimodal Qwen3.5-9B; arquitectura interna del base no disponible |
| Parametros totales | No disponible (el adaptador ocupa 0,2 GB en safetensors; el base Qwen3.5-9B tiene 9B nominales) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del base Qwen3.5-9B, valor no confirmado en la informacion) |
| Tipos de cuantizacion | No disponible (los pesos se publican en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA gestionado con la libreria PEFT sobre el modelo Qwen/Qwen3.5-9B. El tag `qwen3_5` y el pipeline `image-text-to-text` indican que el base es un transformer multimodal con entrada de imagen y texto, aunque no se detalla en la informacion disponible ni el numero de capas, ni la atencion, ni la ventana de contexto efectiva.

No hay informacion sobre el dataset de entrenamiento del adaptador, el numero de tokens vistos, el rango y alpha del LoRA, ni si hubo RLHF/DPO. Las etiquetas `backdoor-auditing` y `clean-control` apuntan a un entrenamiento orientado a servir como referencia limpia en experimentos de auditoria de puertas traseras, pero se desconoce el procedimiento exacto. Tampoco se documentan innovaciones tecnicas adicionales.

## Capacidades

- Generacion de texto y razonamiento heredados del base Qwen3.5-9B, en la medida en que el adaptador no los degrade.
- Procesamiento de imagen y texto (pipeline image-text-to-text declarado).
- Funcion como control limpio en auditorias de backdoors: permite comparar respuestas frente a checkpoints envenenados.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible de forma explicita; depende del base y no esta documentado.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking, vision o audio adicional: no disponible.

## Casos de uso

- Auditoria de puertas traseras: usar este checkpoint como referencia "clean" y comparar sus salidas con las de checkpoints sospechosos para detectar disparadores o comportamientos anómalos.
- Investigacion en seguridad de modelos: servir de base para experimentos reproducibles sobre ataques de backdoor en adaptadores LoRA, dado su caracter de control.
- Evaluacion de robustez de PEFT: medir cuanto se desvia el comportamiento de un adaptador envenenado respecto a este control limpio sobre el mismo base.
- Pruebas de regresion en pipelines de seguridad: integrar el checkpoint en un banco de pruebas que verifique que las defensas detectan adaptadores maliciosos.
- Analisis multimodal controlado: al heredar la entrada image-text-to-text, permite comprobar si un backdoor se activa solo con estimulos visuales concretos.
- Docencia y divulgacion: ilustrar en talleres como se estructura un adaptador LoRA limpio frente a uno comprometido, con un artefacto de 0,2 GB facil de distribuir.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador en si ocupa 0,2 GB, pero la inferencia requiere cargar el base Qwen3.5-9B; en fp16 el base ronda los 18 GB, en 8 bits unos 9-10 GB y en 4 bits unos 5-6 GB (estimaciones orientativas, no confirmadas para este base).
- GPU recomendadas: A100 40/80 GB o H100 para fp16 sin cuantizar; RTX 4090 (24 GB) suficiente para fp16 ajustado o 8 bits; RTX 3090/4080 para cuantizacion 4-8 bits.
- Cabe en GPU de consumo: si, con cuantizacion del base en GPUs de 8-24 GB, siempre que se disponga de una build compatible.
- Opciones de despliegue: PEFT + transformers para cargar el adaptador; vLLM y TGI si soportan el base y adaptadores LoRA; llama.cpp/Ollama solo si existe una conversion GGUF del base, no documentada aqui.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qiusizhan/checkpoint-eb-clean-001 | Adaptador sobre 9B | No disponible | LoRA de auditoria | No disponible | Gated, 12 descargas |
| Qwen/Qwen3.5-9B (base) | 9B | No disponible | Multimodal completo | No disponible en esta ficha | Publico en Hugging Face |
| Adaptadores LoRA genericos sobre Qwen | Variable | Heredado | PEFT | Segun autor | Publicos, muy heterogeneos |

No se dispone de datos de rendimiento para comparar; la comparativa se limita a parametros, tipo de artefacto y disponibilidad.

## Limitaciones y advertencias

- Ausencia de model card: no hay informacion sobre datos de entrenamiento, hiperparametros del LoRA ni evaluacion, lo que impide garantizar su comportamiento.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita su uso y reproducibilidad.
- Licencia no disponible: no puede confirmarse el uso comercial; debe tratarse como no apto para produccion hasta aclararlo.
- Riesgo de alucinacion y sesgos: heredados del base Qwen3.5-9B y no documentados para este adaptador.
- Proposito acotado: es un artefacto de auditoria, no un modelo de proposito general; usarlo fuera de ese contexto carece de garantias.
- Idiomas y contexto: no confirmados; no asumir cobertura multilingue ni una ventana concreta.
- Fecha de creacion futura en los metadatos (2026-10-27): conviene verificar la autenticidad y procedencia del repositorio antes de confiar en el.

## Enlaces

- Hugging Face: https://huggingface.co/qiusizhan/checkpoint-eb-clean-001
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Libreria PEFT: https://github.com/huggingface/peft
