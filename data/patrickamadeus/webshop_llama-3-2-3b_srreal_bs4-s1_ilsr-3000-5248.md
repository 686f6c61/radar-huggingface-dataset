# patrickamadeus/webshop_Llama-3.2-3B_SRreal_bs4-s1_ILSR.3000.5248

## Resumen

webshop_Llama-3.2-3B_SRreal_bs4-s1_ILSR.3000.5248 es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint intermedio de un entrenamiento mas largo: concretamente, los pesos corresponden al paso 3.000 de una programacion de 5.248 pasos, dentro de una ejecucion identificada como `srrws_s1` con la rama `SRreal` del repositorio github.com/patrickamadeus/imagined-experience. El nombre del modelo sugiere un entrenamiento orientado a tareas de tipo WebShop (navegacion y compra en entornos web simulados), aunque la model card no lo confirma de forma explicita.

El modelo conserva la arquitectura y el tamano del Llama-3.2-3B-Instruct original: 3.606.752.256 parametros en formato safetensors, lo que lo situa en la categoria de modelos pequenos aptos para hardware de consumo. No se trata de un modelo de proposito general publicado oficialmente, sino de un artefacto de investigacion que solo distribuye pesos (el estado del optimizador permanece en la maquina de entrenamiento), acompanado de una carpeta `resume/` con la configuracion exacta, los hashes del dataset y el commit de git.

Su relevancia es limitada fuera del contexto del experimento: no hay pipeline declarado, cero descargas, cero likes y la model card es minima. Resulta util como referencia para reproducir el entrenamiento o para estudiar el efecto de un ajuste fino parcial sobre Llama-3.2-3B-Instruct, pero no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama-3.2-3B-Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base soporta 128.000 tokens) |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune del Llama-3.2-3B-Instruct, un transformer decoder-only denso con 3.606.752.256 parametros. No se introduce ninguna modificacion arquitectonica conocida: se mantienen las capas de atencion con RoPE, las capas feed-forward con activacion SwiGLU y el tokenizador del modelo base. Al ser un modelo denso, todos los parametros participan en cada paso de inferencia.

El entrenamiento se realizo sobre una programacion de 5.248 pasos con tamano de lote 4 (indicado por `bs4` en el nombre), y el checkpoint publicado corresponde al paso 3.000, es decir, aproximadamente el 57 % del total. La ejecucion se identifica como `srrws_s1` con la variante `SRreal`, y el repositorio de referencia es github.com/patrickamadeus/imagined-experience. La model card indica que la carpeta `resume/` contiene la configuracion exacta de entrenamiento, los hashes del dataset y el commit de git, pero no se detalla la composicion del dataset, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifica la funcion de perdida ni si el ajuste fino fue supervisado (SFT) o con otro esquema. No hay informacion sobre innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y razonamiento conversacional, heredados del modelo base Llama-3.2-3B-Instruct.
- Generacion de codigo y resolucion de problemas matematicos basicos, segun las capacidades del modelo base.
- Soporte de tool calling y function calling, siempre que el ajuste fino no haya degradado esta capacidad del modelo original.
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno.
- Capacidades multilingues limitadas a las del modelo base (principalmente ingles, con soporte parcial de otros idiomas).
- No se documenta ningun modo especial (thinking, vision, audio) en la informacion disponible.
- El nombre del modelo sugiere un entrenamiento orientado a tareas de WebShop (interaccion con entornos web simulados), pero no se confirma en la model card.

## Casos de uso

- Reproduccion de experimentos de ajuste fino: el checkpoint permite reanudar o comparar el entrenamiento en el paso 3.000 frente a otros pasos de la misma ejecucion, usando la configuracion de `resume/`.
- Investigacion sobre entrenamiento parcial: util para estudiar como evoluciona el rendimiento de Llama-3.2-3B a lo largo de una programacion de 5.248 pasos y que efecto tiene detenerse en el paso 3.000.
- Evaluacion de agentes en entornos WebShop: si el ajuste fino esta orientado a navegacion web, el modelo puede emplearse para probar politicas de compra o seleccion de productos en entornos simulados.
- Prototipado de asistentes conversacionales de bajo coste: al tener 3.600 millones de parametros, puede ejecutarse en una GPU de consumo para pruebas de concepto.
- Generacion de codigo en entornos controlados: el modelo base soporta generacion de codigo; este checkpoint puede servir para validar si el ajuste fino ha preservado esa capacidad.
- Base para nuevos ajustes finos: al estar publicado en safetensors y con licencia Llama 3.2, puede reutilizarse como punto de partida para experimentos posteriores.
- Docencia y formacion: util como ejemplo de artefacto de investigacion con trazabilidad de configuracion, hashes y commit.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 GB; en 4 bits, alrededor de 2,5 GB (aunque el repositorio no incluye pesos cuantizados).
- GPU recomendadas: NVIDIA A100, H100 o L40S para despliegue en produccion; RTX 4090, RTX 3090 o RTX 4080 para inferencia en FP16.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM en FP16 (RTX 3060 Ti, RTX 4060 Ti, RTX 3070) o con cuantizacion en tarjetas de 4-6 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate. Al ser un modelo denso de 3B, se beneficia de tecnicas de batching continuo.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRreal_bs4-s1_ILSR.3000.5248 | 3.606.752.256 | no disponible | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3.210.000.000 (aprox.) | 128.000 tokens | llama3.2 | Hugging Face, ampliamente utilizado |
| Qwen2.5-3B-Instruct | 3.090.000.000 (aprox.) | 32.768 tokens | Apache 2.0 | Hugging Face, ampliamente utilizado |
| Phi-3.5-mini-instruct | 3.820.000.000 (aprox.) | 128.000 tokens | MIT | Hugging Face, ampliamente utilizado |

La comparativa se limita a parametros, contexto y licencia: no hay datos de rendimiento publicados para este checkpoint que permitan comparar benchmarks con las alternativas.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 3.000 de 5.248, por lo que el modelo no ha completado su programacion de entrenamiento y su rendimiento puede ser inferior al de un modelo totalmente entrenado.
- Ausencia de evaluacion: no se han publicado benchmarks, lo que impide conocer su calidad real en tareas concretas.
- Model card minima: no se detalla el dataset, el numero de tokens ni el esquema de entrenamiento, lo que dificulta la reproducibilidad fuera del repositorio de referencia.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de 3B parametros, especialmente en tareas de razonamiento complejo o datos factuales.
- Sesgos: al derivar de Llama-3.2-3B-Instruct, hereda los sesgos del modelo base y los del dataset de ajuste fino, que no se documenta.
- Restricciones de licencia: la licencia llama3.2 impone condiciones para uso comercial y requiere el cumplimiento de la politica de uso aceptable de Meta; no es una licencia de codigo abierto permisiva.
- Idiomas: no se especifican los idiomas soportados; se asume el comportamiento del modelo base, con predominio del ingles.
- Contexto: no se confirma la longitud de contexto efectiva tras el ajuste fino; el modelo base soporta 128.000 tokens, pero el fine-tune podria no preservarla.
- Uso en produccion: no recomendado sin una evaluacion previa, dado que es un artefacto de investigacion con cero descargas y sin pipeline declarado.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRreal_bs4-s1_ILSR.3000.5248
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
