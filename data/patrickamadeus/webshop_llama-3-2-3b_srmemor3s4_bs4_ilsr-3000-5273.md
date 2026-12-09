# patrickamadeus/webshop_Llama-3.2-3B_SRmemoR3S4_bs4_ILSR.3000.5273

## Resumen

`webshop_Llama-3.2-3B_SRmemoR3S4_bs4_ILSR.3000.5273` es un ajuste fino (fine-tuning) del modelo `meta-llama/Llama-3.2-3B-Instruct` de Meta, publicado por el usuario `patrickamadeus` en Hugging Face. Se trata de un checkpoint intermedio de un entrenamiento mas largo: concretamente, los pesos corresponden al paso 3.000 de un calendario de 5.273 pasos, dentro de la rama `repro/srreal` del repositorio `github.com/patrickamadeus/imagined-experience`. El nombre del modelo sugiere un entrenamiento orientado a tareas de tipo WebShop (navegacion y compra en entornos web simulados), aunque la model card no lo confirma explicitamente.

El modelo conserva la arquitectura original de Llama 3.2 3B Instruct (transformer denso con 3.212.749.824 parametros) y hereda su licencia `llama3.2`. El repositorio ocupa 12,9 GB, lo que incluye los pesos en formato safetensors y un directorio `resume/` con la configuracion exacta de entrenamiento, hashes del dataset y el commit de git. No se publican datos de rendimiento, idiomas soportados ni pipeline de uso.

Su relevancia es limitada y muy especifica: se trata de un artefacto de investigacion reproducible (0 descargas, 0 likes en el momento de la consulta) mas que de un modelo listo para produccion. Resulta util para quien quiera reproducir o inspeccionar el proceso de entrenamiento, pero no para uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.2, decoder-only) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no confirmada en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only denso de aproximadamente 3.200 millones de parametros. No se introduce ninguna modificacion arquitectonica conocida: el ajuste es un fine-tuning sobre el checkpoint instruct original. La model card no detalla la composicion del dataset ni el numero de tokens de entrenamiento; solo indica que se trata del paso 3.000 de un calendario de 5.273 pasos, con tamano de batch 4 (segun el sufijo `bs4`) y la etiqueta de brazo `SRmemoR3S4`.

El repositorio incluye un directorio `resume/` con la configuracion exacta de entrenamiento, los hashes del dataset y el commit de git, lo que permite reproducir el proceso. Los pesos del optimizador no se publican (se quedan en la maquina de entrenamiento). No se documenta si hubo RLHF, DPO u otra fase de alineacion adicional; se asume que solo se aplico el fine-tuning supervisado sobre el modelo instruct. El sufijo `ILSR` y el nombre `webshop` apuntan a un entrenamiento con aprendizaje por refuerzo o imitacion sobre el entorno WebShop, pero esto no se confirma en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento conversacional heredados del modelo base Llama 3.2 3B Instruct.
- Capacidad de seguir instrucciones en formato chat (fine-tuning sobre Instruct).
- Posible especializacion en tareas de navegacion web y compra simulada (WebShop), segun el nombre del modelo; no confirmado en la model card.
- Soporte de tool calling: no disponible en la informacion proporcionada (el modelo base lo soporta, pero no se confirma que se conserve tras el fine-tuning).
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Capacidades multilingues: no disponibles.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Investigacion en entornos WebShop: el modelo puede emplearse como checkpoint de referencia para estudiar el efecto del paso de entrenamiento 3.000 frente a otros checkpoints de la misma ejecucion, comparando la evolucion de la politica aprendida.
- Reproducibilidad de experimentos: gracias al directorio `resume/` (config, hashes de dataset y commit), un investigador puede reanudar o auditar el entrenamiento en su propia infraestructura.
- Baseline para ajuste fino sobre Llama 3.2 3B: sirve como punto de partida para experimentos de RL o imitacion en tareas de agente web, dado su bajo coste computacional (3B parametros).
- Evaluacion de degradacion por paso intermedio: al ser un checkpoint a mitad de entrenamiento, permite medir como afecta el numero de pasos a la calidad de las respuestas en tareas de instruccion general.
- Prototipado de agentes de compra simulada: en un entorno controlado, se puede usar para generar trayectorias de navegacion y compararlas con las de un modelo base sin ajustar.
- Docencia y formacion: util como ejemplo practico de fine-tuning de un modelo Llama 3.2 3B con configuracion reproducible y pesos publicados en safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 6,4 GB solo para pesos (3,2B parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica, unos 8-10 GB.
- VRAM estimada en cuantizacion 8 bits: alrededor de 3,5-4 GB; en 4 bits: alrededor de 2-2,5 GB (estimaciones teoricas, no verificadas para este checkpoint).
- GPU recomendadas: A100, H100 o L40S para inferencia en precision completa; RTX 4090, RTX 3090 o RTX 4080 para FP16 con margen.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion, y en 12-16 GB en FP16.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers (siempre que se conviertan los pesos a los formatos correspondientes; el repo solo publica safetensors).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRmemoR3S4_bs4_ILSR.3000.5273 | 3,21B | no disponible | llama3.2 | Hugging Face (0 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | 128K (segun model card oficial) | llama3.2 | Hugging Face (ampliamente usado) |
| Qwen2.5-3B-Instruct | 3,09B | 32K (128K con RoPE scaling) | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,82B | 128K | MIT | Hugging Face |

La comparativa se limita a parametros, contexto y licencia; no hay datos de rendimiento publicados para este checkpoint que permitan comparar calidad. Frente al modelo base, la unica diferencia documentada es el fine-tuning adicional y el caracter intermedio del checkpoint.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 3.000 de 5.273, por lo que no representa el estado final del entrenamiento y su calidad puede ser inferior a la de un modelo completamente entrenado.
- Ausencia de evaluacion: no hay benchmarks, metricas ni validacion publicada; no se puede afirmar su rendimiento en ninguna tarea.
- Sesgos: hereda los sesgos del modelo base Llama 3.2 3B Instruct, no documentados en esta ficha.
- Riesgo de alucinacion: presente, como en cualquier modelo de lenguaje de este tamano; no se ha medido su incidencia.
- Limitaciones de contexto e idioma: no documentadas; se desconoce si el fine-tuning ha reducido la ventana de contexto o el soporte multilingue del modelo base.
- Licencia: `llama3.2`, que impone restricciones de uso comercial y requiere aceptar los terminos de Meta; el uso en produccion exige revisar la licencia completa.
- Uso en produccion: no recomendado sin una evaluacion previa, dado que es un artefacto de investigacion con 0 descargas y sin pipeline definido.
- Reproducibilidad: depende de la disponibilidad del repositorio `github.com/patrickamadeus/imagined-experience` y de los hashes de dataset incluidos en `resume/`.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRmemoR3S4_bs4_ILSR.3000.5273
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`)
