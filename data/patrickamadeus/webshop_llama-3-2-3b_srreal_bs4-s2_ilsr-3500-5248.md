# patrickamadeus/webshop_Llama-3.2-3B_SRreal_bs4-s2_ILSR.3500.5248

## Resumen

webshop_Llama-3.2-3B_SRreal_bs4-s2_ILSR.3500.5248 es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint intermedio extraido del paso 3.500 de un entrenamiento programado para 5.248 pasos, dentro de una ejecucion identificada como `srrws_s2`, brazo `SRreal`, en la rama `repro/srreal` del repositorio github.com/patrickamadeus/imagined-experience. El nombre del modelo sugiere un entrenamiento orientado a tareas de tipo WebShop (compra interactiva en entornos simulados), aunque la model card no lo confirma explicitamente.

El modelo conserva la arquitectura original de Llama 3.2 3B Instruct: un transformer decoder-only denso de 3.606.752.256 parametros (segun los pesos en safetensors), con la licencia comunitaria llama3.2 heredada del modelo base. El repositorio ocupa 7,2 GB e incluye unicamente los pesos, no el estado del optimizador, que permanece en la maquina de entrenamiento. La carpeta `resume/` contiene la configuracion exacta de entrenamiento, los hashes del dataset y el commit de git.

Su relevancia es limitada y de nicho: se trata de un artefacto de investigacion reproducible, con cero descargas y cero likes en el momento de la consulta, sin model card descriptiva de capacidades ni evaluaciones publicadas. Resulta util como referencia para reproducir experimentos de ajuste fino sobre Llama 3.2 3B Instruct, pero no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128.000 tokens, pero el fine-tune no lo documenta) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no hay GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only denso con atencion causal, normalizacion RMSNorm y activacion SwiGLU, entrenado originalmente por Meta con alineamiento por instrucciones. El fine-tune no modifica la arquitectura: los pesos publicados suman 3.606.752.256 parametros, coherentes con el modelo base.

Los detalles del entrenamiento son escasos. La model card indica que se trata del paso 3.500 de un schedule de 5.248 pasos, con nombre de ejecucion `srrws_s2`, brazo `SRreal` y batch size aparente de 4 con 2 pasos de acumulacion (segun el sufijo `bs4-s2`). El identificador `ILSR.3500.5248` apunta a un esquema de checkpoints intermedios. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF, DPO o cualquier otra fase de alineamiento adicional. La carpeta `resume/` del repositorio contiene la configuracion exacta, los hashes del dataset y el commit de git, lo que permite reproducir el experimento, pero esa informacion no se detalla en la model card.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Llama 3.2 3B Instruct.
- Razonamiento basico y respuesta a instrucciones, en la medida en que el fine-tune no las haya degradado.
- Capacidades multilingues no documentadas para este checkpoint concreto; el modelo base soporta varios idiomas, pero no hay evaluacion especifica.
- Soporte de tool calling y function calling: no documentado en este fine-tune.
- Soporte de agentes y razonamiento multi-paso: no documentado; el nombre del modelo sugiere entrenamiento en entornos interactivos tipo WebShop, pero no se confirma.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Reproduccion de experimentos de ajuste fino: el checkpoint permite retomar o comparar el estado del modelo en el paso 3.500 frente a otros brazos de la misma ejecucion, usando la configuracion de `resume/`.
- Investigacion en entornos interactivos simulados: si el nombre del modelo refleja un entrenamiento sobre WebShop, puede emplearse como punto de partida para estudiar el comportamiento de un modelo de 3B en tareas de compra o navegacion simulada.
- Analisis de degradacion por sobreajuste: al ser un checkpoint intermedio, sirve para medir como evolucionan las capacidades del modelo base a lo largo del entrenamiento.
- Base para nuevos fine-tunes: al conservar la arquitectura y licencia de Llama 3.2 3B Instruct, puede reutilizarse como inicializacion en experimentos academicos.
- Evaluacion comparativa de checkpoints: util para estudiar la relacion entre pasos de entrenamiento y metricas de calidad en tareas de instruccion.
- Docencia y divulgacion: ejemplo practico de publicacion de checkpoints intermedios con trazabilidad (hashes, commit, configuracion) para ensenar buenas practicas de reproducibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 GB; en 4 bits, alrededor de 2,5 GB (aunque no se publican cuantizaciones oficiales, es posible generarlas a partir de los safetensors).
- GPU recomendadas: A100, H100 o L40S para despliegue en fp16 con contextos largos; RTX 4090, RTX 3090 o RTX 4080 para inferencia en fp16 con contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizaciones de 8 o 4 bits, y en 12-16 GB en fp16.
- Opciones de despliegue: vLLM, TGI, llama.cpp (tras conversion a GGUF), Ollama y transformers con PyTorch.
- Latencia y throughput: no disponibles; no se han publicado mediciones para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRreal_bs4-s2_ILSR.3500.5248 | 3,6 B | no disponible | llama3.2 | Hugging Face (0 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 tokens | llama3.2 | Hugging Face (oficial de Meta) |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 tokens (128K con RoPE scaling) | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8 B | 128.000 tokens | MIT | Hugging Face |

La comparativa se limita a parametros, contexto y licencia, ya que no hay benchmarks publicados para el checkpoint de patrickamadeus. Frente al modelo base, este fine-tune no documenta mejoras medibles y su contexto efectivo no esta verificado.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 3.500 de 5.248, por lo que no representa el estado final del entrenamiento y puede presentar un rendimiento inferior al modelo base en tareas generales.
- Ausencia de evaluacion: no hay benchmarks, ni evaluacion cualitativa, ni model card descriptiva de capacidades.
- Riesgo de sobreajuste al dataset de entrenamiento: al ser un fine-tune especializado (posiblemente WebShop), puede degradar capacidades generales de instruccion.
- Alucinacion: como todo modelo de 3B, presenta riesgo de generar contenido incorrecto, especialmente en dominios no cubiertos por el entrenamiento.
- Sesgos: hereda los sesgos del modelo base Llama 3.2 3B Instruct; no se documenta ninguna mitigacion adicional.
- Idiomas: no se especifica que idiomas conserva o pierde tras el fine-tune.
- Licencia: la Llama 3.2 Community License impone restricciones de uso comercial (limite de 700 millones de usuarios mensuales para productos derivados) y obligaciones de atribucion; conviene revisar los terminos antes de cualquier despliegue.
- Reproducibilidad: la configuracion y los hashes estan en `resume/`, pero no se verifica que el dataset sea publico.
- Sin soporte ni mantenimiento: cero descargas y cero likes; no hay garantia de actualizaciones ni de soporte por parte del autor.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRreal_bs4-s2_ILSR.3500.5248
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
