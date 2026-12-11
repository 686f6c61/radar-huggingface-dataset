# patrickamadeus/webshop_Llama-3.2-3B_MemoSimR3S4_bs4_ILSR.3000.5080

## Resumen

`patrickamadeus/webshop_Llama-3.2-3B_MemoSimR3S4_bs4_ILSR.3000.5080` es un ajuste fino completo de `meta-llama/Llama-3.2-3B-Instruct` orientado a la resolucion de tareas de compra online en el entorno WebShop. No es un modelo de proposito general: es un checkpoint intermedio de un experimento de investigacion sobre agentes que aprenden a partir de experiencia simulada y reflexion, publicado por el usuario patrickamadeus dentro del repositorio `imagined-experience`.

El nombre codifica toda la configuracion del entrenamiento: benchmark `webshop`, brazo experimental `MemoSimR3S4`, batch efectivo de 4 filas por paso y una unica etapa `ILSR` que combina filas de experto con filas de reflexion generadas por un modelo del mundo (Qwen3.8-27B-FP8). Los pesos corresponden al paso 3.000 de una planificacion de 5.080 pasos, es decir, un 59 % de una epoca sobre 20.319 filas: es un snapshot a mitad de entrenamiento, no un modelo final.

Su relevancia es acotada y experimental. Sirve para reproducir y auditar una linea concreta de investigacion sobre agentes con memoria y simulacion, y como punto de partida para quien quiera extender el ajuste. No esta pensado para uso en produccion ni como sustituto de un modelo de instrucciones general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2), ajuste fino completo |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima usada en entrenamiento; contexto nativo de Llama 3.2 3B no especificado en la informacion disponible) |
| Tipos de cuantizacion | no disponible (el repositorio solo contiene safetensors en bf16) |
| Idiomas soportados | no disponible (hereda los del modelo base, no declarados en la model card) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 12,9 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Paso de entrenamiento | 3.000 de 5.080 (0,59 epocas) |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct sin modificaciones estructurales: un transformer decoder-only denso con atencion causal estandar. El autor realiza un ajuste fino completo (todos los parametros) mediante LlamaFactory SFT, con learning rate 1e-5, scheduler coseno con un 3 % de warmup por etapa, precision bf16, AdamW paginado de 8 bits, longitud maxima de 4.096 tokens y semilla 0. No hay destilacion, poda ni decodificacion especulativa.

El dataset de la etapa `ILSR` mezcla y baraja dos fuentes: 15.678 filas de experto publicadas en `osunlp/early-experience` (fichero `webshop/expert_sft.jsonl`) y 4.641 filas de reflexion generadas por Qwen3.8-27B-FP8 a partir de resultados del modelo del mundo MemoSim (r2 mas reglas de dominio S4, sin U2, decision D-126), filtradas con el modelo base segun las decisiones D-108 y D-122. El total son 20.319 filas, de las que el checkpoint ha consumido el 59 %. El estado del optimizador no se publica; el directorio `resume/` del repositorio contiene la configuracion exacta, los hashes de los datasets y el commit de git.

## Capacidades

- Generacion de texto y razonamiento de instrucciones heredados del modelo base Llama 3.2 3B Instruct.
- Ejecucion de trayectorias de agente en el entorno WebShop: busqueda de productos, navegacion por el catalogo y seleccion de articulos para cumplir un objetivo de compra sintetico.
- Formato de interaccion de tipo texto-accion propio de WebShop, con hasta 15 pasos por episodio segun la evaluacion publicada.
- Aprendizaje a partir de reflexion: el entrenamiento incorpora filas donde el modelo razona sobre resultados previos simulados, lo que busca mejorar la planificacion multi-paso.
- Soporte de tool calling / function calling: no disponible de forma nativa; depende de lo que ofrezca el modelo base y no se documenta en esta ficha.
- Capacidades multimodales (vision, audio): no disponibles.
- Modo thinking explicito: no disponible; la model card no menciona etiquetas think.

## Casos de uso

- Investigacion en agentes de compra: reproducir el experimento `MemoSimR3S4` con el mismo dataset, semilla y configuracion para comparar curvas de exito frente a otros brazos del repositorio `imagined-experience`.
- Evaluacion de aprendizaje por reflexion: usar el checkpoint como linea base intermedia para medir cuanto aportan las 4.641 filas de reflexion frente a un ajuste solo con filas de experto.
- Ablaciones de datos: al estar publicado el paso 3.000 de 5.080, permite estudiar el efecto del numero de pasos y del filtrado de datos (D-108, D-122) sobre el exito en WebShop.
- Generacion de trayectorias sinteticas: el modelo puede producir secuencias de acciones de compra que sirvan como datos de entrenamiento para modelos mayores o para sistemas de recuperacion.
- Docencia y divulgacion: ejemplo compacto y ejecutable en una sola GPU de como se construye un agente con memoria y modelo del mundo sin recurrir a modelos de decenas de miles de millones de parametros.
- Pruebas de infraestructura de agentes: integrarlo en el pipeline de `verl-agent` para validar el bucle de evaluacion (256 episodios, 1.000 productos, temperatura 0,4) antes de escalar a modelos mayores.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Configuracion |
|---|---|---|---|
| WebShop | Tasa de exito | 33,6 | 256 episodios, semillas 1000+, 1.000 productos, 15 pasos, temperatura 0,4 |
| WebShop | Score | 65,3 | Misma configuracion |

Los resultados corresponden a los pesos del paso 3.000 de 5.080. No se han publicado en la informacion disponible comparaciones con otros modelos ni resultados de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,5 GB solo para pesos, mas cache KV y activaciones; en la practica, unos 10-12 GB para secuencias de 4.096 tokens.
- VRAM estimada en cuantizacion de 8 bits: unos 3,5-4 GB de pesos. En 4 bits: unos 2 GB de pesos. Estas cuantizaciones no estan publicadas en el repositorio y habria que generarlas.
- GPU recomendadas: A100 40 GB u H100 para entrenamiento y evaluacion a gran escala; RTX 4090, RTX 3090 o L40S para inferencia en bf16.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en bf16 (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080) y en tarjetas de 8 GB si se cuantiza.
- Opciones de despliegue: vLLM y TGI para servido en bf16; llama.cpp y Ollama tras convertir los pesos a GGUF; transformers con `AutoModelForCausalLM` para scripts de evaluacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WebShop (exito / score) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint | 3,21 B | 4.096 (entrenamiento) | 33,6 / 65,3 | llama3.2 | Hugging Face, safetensors |
| meta-llama/Llama-3.2-3B-Instruct | 3,21 B | no disponible en esta ficha | no disponible | llama3.2 | Hugging Face |
| Modelos de agente WebShop del repositorio `imagined-experience` (otros brazos) | 3,21 B | 4.096 | no disponible en esta ficha | llama3.2 | Hugging Face, segun el autor |

La comparacion con el modelo base y con otros brazos del mismo experimento no puede cuantificarse porque la model card no publica sus resultados. No se dispone de datos de alternativas de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 3.000 de 5.080): no ha completado su planificacion de entrenamiento y su rendimiento final puede diferir.
- Entrenado exclusivamente para WebShop con objetivos sinteticos; el dominio de generalizacion fuera de ese entorno no esta evaluado y probablemente sea pobre.
- Riesgo de alucinacion en la seleccion de productos: el modelo puede elegir articulos inexistentes o inventar atributos del catalogo.
- La evaluacion se limita a 256 episodios con temperatura 0,4; la varianza de esa muestra no se reporta, por lo que el 33,6 % de exito debe tomarse con cautela.
- Idiomas soportados no declarados; el dataset de entrenamiento es en ingles, lo que puede degradar el rendimiento en castellano.
- Licencia llama3.2: uso comercial permitido bajo los terminos de la licencia de Llama 3.2, con obligaciones de atribucion y restricciones de la politica de uso aceptable de Meta. Verificar antes de cualquier despliegue.
- No se publica el estado del optimizador ni los pesos finales; reanudar el entrenamiento exige reconstruir el estado desde `resume/`.
- Sin datos de cuantizacion oficiales: cualquier GGUF o AWQ disponible seria una conversion de terceros no validada por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_MemoSimR3S4_bs4_ILSR.3000.5080
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience
- Dataset de experto WebShop: https://huggingface.co/datasets/osunlp/early-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Entorno de evaluacion verl-agent: no disponible como enlace directo en la informacion proporcionada.
