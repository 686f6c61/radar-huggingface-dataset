# Zaluski/laya-onnx

## Resumen

`Zaluski/laya-onnx` es un repositorio de grafos ONNX exportados a partir del checkpoint `convaiinnovations/laya`, un modelo orientado a la comprobacion de terminacion de conversaciones (termination checkup) dentro del ecosistema `cosh` de ConvAI Innovations. No es un modelo de lenguaje generativo al uso: los grafos publicados actuan como clasificadores de decision que reciben tokens, mascaras y marcadores posicionales, y devuelven logits y logits de activacion para decidir si una interaccion debe finalizar.

El repositorio lo mantiene el usuario Zaluski como espejo listo para produccion, con tres subcarpetas (`english`, `multilingual` y `typed-decisions`), cada una con su propio grafo, tokenizador y fichero de configuracion `rl_agent_config.json`. La exportacion se hizo con `cosh-onnx` 0.1.0 mediante `torch.onnx.export` en modo dynamo, opset 18 y pesos externalizados. El tamano total del repo es de aproximadamente 4,7 GB.

Es relevante porque ofrece una via de despliegue en CPU sin dependencia de PyTorch, con ejes dinamicos de batch, secuencia y marcadores, verificacion de integridad por SHA-256 y una variante multilingue con tokenizador de 34 MB. Resulta util para equipos que quieran integrar un detector de fin de conversacion en pipelines ligeros sin cargar un runtime completo de aprendizaje profundo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer exportado a ONNX (grafo de decision para termination checkup) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ejes de secuencia dinamicos en el grafo) |
| Tipos de cuantizacion | fp32; variante int8 weight-only dinamica cuando existe el fichero `*.int8.onnx` |
| Idiomas soportados | ingles (`english`); multilingue (`multilingual`); `typed-decisions` sin detalle |
| Licencia | no disponible |
| Formato de pesos | ONNX con pesos externalizados (`laya.onnx` + `laya.onnx.data`), tokenizador JSON |

## Arquitectura y entrenamiento

El material disponible no describe la arquitectura interna del checkpoint original mas alla de que se exporta como grafo ONNX con opset 18 y ejes dinamicos de batch, secuencia y marcadores. El contrato del grafo define cinco entradas (`input_ids`, `attention_mask`, `marker_pos`, `marker_mask`, `qtype`) y dos salidas (`logits`, `act_logits`), lo que sugiere un modelo de clasificacion condicionada por marcadores posicionales y por un tipo de consulta (`qtype`), mas que un generador autoregresivo convencional.

No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El nombre del fichero de configuracion (`rl_agent_config.json`) apunta a un componente entrenado o configurado en un contexto de agente con refuerzo, pero no hay detalle publicado. La innovacion tecnica destacable es la exportacion con pesos externalizados y ejes dinamicos, que permite lotes y longitudes variables sin recompilar el grafo.

## Capacidades

- Clasificacion de terminacion de conversacion: genera `logits` y `act_logits` para decidir si una interaccion debe cerrarse.
- Condicionamiento por marcadores: usa `marker_pos` y `marker_mask` para senalar posiciones relevantes en la secuencia.
- Condicionamiento por tipo de consulta: la entrada `qtype` permite variar el comportamiento del grafo segun la clase de decision.
- Procesamiento por lotes con ejes dinamicos de batch y secuencia.
- Soporte multilingue en la variante `multilingual`, con tokenizador de aproximadamente 34 MB.
- Variante `typed-decisions` para decisiones tipadas.
- Ejecucion en CPU mediante ONNX Runtime, sin PyTorch.
- No se documenta tool calling, function calling, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Deteccion de fin de conversacion en chatbots: el grafo recibe la secuencia y los marcadores y devuelve logits para decidir si cerrar el turno, lo que permite automatizar el corte sin un LLM generativo.
- Moderacion de sesiones en atencion al cliente: integrado como paso previo o posterior a un agente conversacional, marca conversaciones resueltas para liberar recursos y disparar encuestas.
- Enrutado en pipelines de agentes: la salida `act_logits` puede usarse como senal para decidir si el agente debe seguir actuando o detenerse.
- Despliegue en entornos sin GPU: al ser ONNX con runtime de CPU, encaja en contenedores ligeros y servicios de borde donde no hay acelerador disponible.
- Procesamiento por lotes de transcripciones: con ejes dinamicos de batch y secuencia, permite clasificar miles de dialogos en un job nocturno.
- Soporte multilingue en plataformas globales: la variante `multilingual` cubre conversaciones en varios idiomas con un unico grafo.
- Verificacion de integridad en produccion: el `sha256sums.txt` permite validar artefactos en el arranque del servicio y detectar corrupciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en despliegue CPU; en GPU, el grafo `english` con pesos externalizados ocupa aproximadamente 1,69 GB en fp32.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria para la variante `english` en fp32; no se especifican modelos concretos.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 4 GB o mas, aunque no hay confirmacion del autor.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), integracion via el crate `cosh-onnx`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de clasificacion de terminacion de conversacion exportados a ONNX.

## Limitaciones y advertencias

- No hay model card detallada del checkpoint original: se desconoce el dataset, el proceso de entrenamiento y los sesgos.
- La licencia no esta declarada, lo que impide confirmar si el uso comercial esta permitido.
- El modelo no es generativo: no debe emplearse para producir texto, codigo ni razonamiento abierto.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero si de falsos positivos y negativos en la decision de terminacion.
- La cobertura idiomatica real de la variante `multilingual` no esta documentada.
- El repo incluye ficheros de gran tamano (pesos externalizados de 1,69 GB) que requieren verificacion con `sha256sums.txt` tras la descarga.
- La variante int8 solo se menciona como posible; su presencia no esta garantizada en todas las subcarpetas.
- No hay informacion sobre latencia ni sobre comportamiento en produccion a gran escala.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Zaluski/laya-onnx
- Checkpoint de origen: https://huggingface.co/convaiinnovations/laya
- Repositorio `cosh`: https://github.com/convaiinnovations/cosh
