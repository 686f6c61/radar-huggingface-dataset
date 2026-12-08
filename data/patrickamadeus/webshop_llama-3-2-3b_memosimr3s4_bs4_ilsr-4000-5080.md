# patrickamadeus/webshop_Llama-3.2-3B_MemoSimR3S4_bs4_ILSR.4000.5080

## Resumen

webshop_Llama-3.2-3B_MemoSimR3S4_bs4_ILSR.4000.5080 es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El nombre del repositorio codifica el escenario de entrenamiento: un entorno WebShop (agente de compras web), la arquitectura base Llama-3.2-3B, una variante de metodo denominada "MemoSimR3S4", un tamano de batch de 4 y un checkpoint intermedio en el paso 4.000 de un total de 5.080. Se trata por tanto de un artefacto de investigacion, no de un modelo listo para produccion.

El modelo conserva la arquitectura Transformer decoder-only de Llama-3.2-3B-Instruct, con 3.212.749.824 parametros segun los pesos en safetensors, y hereda la licencia Llama 3.2. El autor indica que los pesos corresponden al paso 4.000 de un entrenamiento mas largo y que el estado del optimizador no se publica; la carpeta `resume/` del repositorio contiene la configuracion exacta de entrenamiento, los hashes del dataset y el commit de git, lo que facilita la reproducibilidad.

Su relevancia es acotada: se enmarca en la linea de trabajo sobre agentes que aprenden en entornos simulados (repo github.com/patrickamadeus/imagined-experience, rama repro/srreal) y sirve como punto de control para estudiar el efecto de distintas variantes de entrenamiento sobre un modelo pequeno de instrucciones. No hay pipeline declarado, cero descargas y cero likes en el momento de la consulta, lo que confirma su caracter experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), derivada de meta-llama/Llama-3.2-3B-Instruct |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (heredada de Llama-3.2-3B-Instruct; no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se declaran variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama-3.2-3B-Instruct: un Transformer decoder-only con atencion causal, normalizacion RMSNorm y activaciones SwiGLU, ajustado por instrucciones en su version original. El fine-tune publicado no modifica la topologia, sino los pesos: se trata de un entrenamiento adicional sobre el checkpoint base, del cual solo se conservan los pesos finales del paso 4.000.

El autor documenta que el entrenamiento forma parte de una ejecucion de 5.080 pasos (run NR_RUN=srrwsmemoqr3s4, brazo MemoSimR3S4, rama repro/srreal del repositorio imagined-experience), con batch de 4. El nombre sugiere un escenario WebShop y una variante de metodo "MemoSim" con configuracion R3S4, pero la model card no detalla la composicion del dataset, el numero de tokens vistos, ni si se aplicaron tecnicas de RLHF, DPO o aprendizaje por refuerzo. Tampoco se describen innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.). La carpeta `resume/` contiene la configuracion exacta, los hashes del dataset y el commit de git, que son la fuente autorizada para reconstruir el proceso.

## Capacidades

- Generacion de texto y seguimiento de instrucciones, heredadas del modelo base Llama-3.2-3B-Instruct.
- Razonamiento basico y conversacion multi-turno, condicionados por el ajuste original.
- Capacidad potencial de actuacion como agente en entornos tipo WebShop, dado el escenario de entrenamiento declarado en el nombre del repositorio (no verificada en la informacion disponible).
- Soporte de tool calling / function calling: no confirmado en la model card; el modelo base Llama-3.2-3B-Instruct lo soporta de forma nativa, pero el fine-tune no documenta si lo conserva.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Investigacion sobre aprendizaje de agentes en entornos simulados: el checkpoint permite reproducir y comparar el efecto de la variante MemoSimR3S4 frente al modelo base en tareas de WebShop, usando la configuracion de `resume/` para replicar el entrenamiento.
- Analisis de checkpoints intermedios: al ser el paso 4.000 de 5.080, sirve para estudiar la evolucion del rendimiento a lo largo del entrenamiento y comparar con el checkpoint final.
- Evaluacion de tecnicas de ajuste fino sobre modelos de 3B: util como linea base en experimentos academicos sobre metodos de simulacion de memoria o de experiencia imaginada.
- Generacion de texto asistida en prototipos: para tareas de redaccion o resumen de baja exigencia donde un modelo de 3B es suficiente, siempre que se valide su comportamiento tras el fine-tune.
- Experimentos de destilacion o comparacion de arquitecturas: su tamano permite ejecutarlo en una sola GPU consumer y usarlo como referencia frente a modelos mayores.
- Reproducibilidad de pipelines de entrenamiento: el repositorio incluye hashes de dataset y commit de git, lo que facilita auditar el proceso y reutilizarlo en otros entornos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,5 GB en fp16 (3,2B parametros x 2 bytes) y alrededor de 3,5-4 GB en cuantizacion de 8 bits; en 4 bits, en torno a 2 GB, aunque no se publican pesos cuantizados.
- GPU recomendadas: A100, H100 o L40S para inferencia en fp16 con margen; RTX 4090, RTX 3090 o RTX 4080 para uso en fp16 en una sola tarjeta.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en fp16 y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama, siempre que se conviertan los pesos safetensors a los formatos correspondientes; no se distribuyen GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_MemoSimR3S4_bs4_ILSR.4000.5080 | 3,21B | no disponible | Llama 3.2 | Hugging Face (repo experimental) |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | 128K (segun model card oficial) | Llama 3.2 | Hugging Face |
| Qwen2.5-3B-Instruct | 3,09B | 32K (ampliable) | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8B | 128K | MIT | Hugging Face |

La comparativa se limita a parametros, contexto y licencia, ya que no hay datos de rendimiento publicados para el modelo objeto de esta ficha.

## Limitaciones y advertencias

- Modelo experimental: cero descargas y cero likes, sin pipeline declarado ni evaluacion publicada; no debe usarse en produccion sin validacion previa.
- Checkpoint intermedio: corresponde al paso 4.000 de 5.080, por lo que no es el resultado final del entrenamiento.
- Sesgos conocidos: no documentados; hereda los del modelo base Llama-3.2-3B-Instruct, que no se detallan en la model card.
- Riesgo de alucinacion: inherente a los modelos de 3B y no cuantificado para este fine-tune.
- Limitaciones de contexto e idioma: no disponibles; el fine-tune podria haber alterado el comportamiento multilingue del modelo base.
- Restricciones de licencia: la licencia Llama 3.2 impone condiciones de uso comercial y de atribucion; debe revisarse antes de cualquier despliegue.
- Ausencia de estado del optimizador y de pesos cuantizados: limita la reanudacion exacta del entrenamiento y el despliegue ligero sin conversion manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_MemoSimR3S4_bs4_ILSR.4000.5080
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
