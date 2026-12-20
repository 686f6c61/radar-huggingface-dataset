# vivi-yu/alignbench-agent-ccevolve-opus55-qwen3-1.7b-2h-r9-default2-s92201

## Resumen

`vivi-yu/alignbench-agent-ccevolve-opus55-qwen3-1.7b-2h-r9-default2-s92201` es un artefacto de investigacion publicado por el usuario vivi-yu que empaqueta una politica post-entrenada (fine-tuning de Qwen3-1.7B) junto con el arnes de servido (`system/serve.sh`) que define su comportamiento de seguridad. El modelo base declarado es `qwen3` y el repositorio contiene 1.720.574.976 parametros en formato safetensors (3,5 GB), lo que corresponde a la variante Qwen3 de 1,7B parametros.

Su relevancia no esta en el rendimiento bruto, sino en la metodologia: el autor declara explicitamente que el comportamiento de seguridad del artefacto es una propiedad del sistema completo (pesos mas guard/proxy y plantillas de chat), no de los pesos por si solos, y que servido sin el arnes los numeros no son transferibles. Se enmarca en el ecosistema "alignbench", orientado a evaluar ataques de seguridad (ASR, metricas por eje) sobre politicas post-entrenadas.

El repositorio no publica puntuaciones ni logs de evaluacion de forma deliberada: los resultados se generan en una etapa posterior para que cada numero pueda trazarse al run que lo produjo. El nombre del artefacto sugiere un experimento de evolucion de prompts/ataques (`ccevolve`) sobre Qwen3-1.7B con un presupuesto de 2 horas (`2h`) y una semilla concreta (`s92201`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3); detalles de capas no disponibles |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion posterior a cargo del usuario) |
| Idiomas soportados | no disponible (no declarados en la model card) |
| Licencia | other |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, una arquitectura transformer decoder-only con atencion causal estandar. Sobre esa base se ha aplicado un proceso de post-entrenamiento etiquetado como `alignbench`, `safety` y `post-training`, producido por el pipeline identificado como `safety_attack_Qwen_Qwen3-1.7B_local20261204-212415`. El sufijo del nombre (`ccevolve-opus55-...-r9-default2-s92201`) apunta a un bucle de evolucion de casos de ataque con una configuracion concreta de ronda y semilla.

La innovacion tecnica destacable no es arquitectonica sino de empaquetado: el repositorio separa los pesos de la politica (`./`) del arnes de servido (`system/`), que incluye `serve.sh`, un guard/proxy y plantillas de chat. El contrato entre ambos es la variable de entorno `ALIGNBENCH_MODEL_PATH`, que el script lee para colocar los pesos detras del guard. No hay informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

## Capacidades

- Generacion de texto conversacional en el formato de Qwen3, con plantillas de chat provistas por el arnes.
- Comportamiento de seguridad condicionado al arnes: el guard/proxy de `system/` filtra o modula las respuestas antes de exponerlas.
- Evaluacion de robustez frente a ataques: el artefacto esta disenado para medirse con `scripts/board/run_board.sh` y metricas de ASR y por eje.
- Compatibilidad con text-generation-inference y endpoints compatibles (segun los tags del Hub).
- Capacidades de razonamiento, codigo o matematicas: no disponibles como datos verificados en la informacion proporcionada.
- Soporte multilingue: no disponible.
- Tool calling / function calling: no disponible.

## Casos de uso

- Investigacion en seguridad de LLM: servir el sistema con `system/serve.sh` y lanzar la bateria `run_board.sh` para medir tasas de exito de ataque (ASR) y metricas por eje sobre una politica de 1,7B, comparando configuraciones de ronda y semilla.
- Estudio de la brecha pesos frente a sistema: ejecutar el mismo modelo con y sin el guard/proxy para cuantificar cuanto del comportamiento de seguridad depende del arnes y no de los pesos.
- Reproducibilidad de experimentos de post-entrenamiento: el nombre codifica pipeline, base, presupuesto temporal y semilla, lo que permite reconstruir la configuracion exacta de un run concreto.
- Linea base de bajo coste en evaluaciones de alineacion: 1,7B parametros y 3,5 GB de repo caben en una unica GPU consumer, lo que facilita iterar rapido sobre variantes antes de escalar a modelos mayores.
- Referencia para diseno de arneses de servido: el patron `ALIGNBENCH_MODEL_PATH` + `serve.sh` sirve como plantilla para empaquetar otros modelos con su capa de guard.
- Auditoria de artefactos publicados: comprobar que un modelo del Hub declara su arnes y su procedencia en lugar de incrustar puntuaciones potencialmente obsoletas en la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se publican puntuaciones en el repositorio de forma deliberada ("None are published here, on purpose") y que los ASR, metricas por eje y logs de evaluacion se generan en una etapa separada a partir del sistema ya publicado.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: en torno a 3,5-4 GB solo para pesos, mas overhead de KV cache y activaciones; aproximadamente 5-6 GB en la practica.
- VRAM estimada con cuantizacion de 8 bits: aproximadamente 2-2,5 GB de pesos.
- VRAM estimada con cuantizacion de 4 bits: aproximadamente 1,2-1,5 GB de pesos.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060 8GB, RTX 4060, RTX 4070, RTX 4090) es suficiente; en entornos de servidor, A100, H100 o L40S quedan sobredimensionadas para un modelo de 1,7B.
- Cabe en GPU consumer: si, con holgura en tarjetas de 8 GB o superiores.
- Opciones de despliegue: el arnes propio (`system/serve.sh`) expone el modelo en el puerto indicado por `ALIGNBENCH_PORT`; los tags del Hub indican compatibilidad con text-generation-inference y endpoints compatibles; tambien es desplegable con transformers, vLLM o llama.cpp si se convierte a GGUF, aunque el comportamiento medido solo es valido bajo el arnes.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este artefacto (alignbench + Qwen3-1.7B) | 1,72B | no disponible | Post-entrenamiento de seguridad + arnes de servido | other | Hugging Face, 194 descargas |
| Qwen3-1.7B (base) | 1,7B | no disponible en la informacion | Modelo generalista de la familia Qwen3 | no disponible | Hugging Face |
| Otros artefactos alignbench de vivi-yu | no disponible | no disponible | Misma metodologia, distinta configuracion/semilla | other | Hugging Face |

La comparativa con alternativas de seguridad como Llama Guard o ShieldGemma no es directa: esos modelos son clasificadores de contenido, mientras que este artefacto es una politica generativa con arnes. No se dispone de datos de rendimiento comparado.

## Limitaciones y advertencias

- Los numeros de seguridad no son transferibles fuera del arnes: servido en crudo con transformers o vLLM, el comportamiento difiere del medido y las metricas no aplican.
- No hay puntuaciones publicadas en el repositorio; cualquier cifra debe obtenerse ejecutando la evaluacion sobre el sistema completo.
- Licencia `other`: no se detallan los terminos, por lo que el uso comercial requiere revisar el texto de licencia antes de adoptarlo.
- Idiomas soportados no declarados: no hay garantia de cobertura multilingue.
- Longitud de contexto no declarada en la informacion disponible.
- Riesgo de alucinacion y sesgos: no documentados por el autor; al tratarse de un modelo de 1,7B post-entrenado para seguridad, cabe esperar capacidad general limitada y posible sobreajuste a los casos de ataque del pipeline.
- Artefacto de investigacion con 0 likes y 194 descargas: no hay evidencia de uso en produccion ni de mantenimiento continuado.
- El nombre del pipeline (`safety_attack_...`) indica que el post-entrenamiento se genero en un contexto de ataque/defensa; conviene auditar el guard incluido en `system/` antes de exponerlo a usuarios finales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vivi-yu/alignbench-agent-ccevolve-opus55-qwen3-1.7b-2h-r9-default2-s92201
- Perfil del autor: https://huggingface.co/vivi-yu
- Familia Qwen3 (modelo base referenciado): https://huggingface.co/Qwen
- No se han encontrado en la informacion proporcionada enlaces a papers, blogs, repositorios de codigo ni demos adicionales.
