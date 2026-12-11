# patrickamadeus/webshop_Llama-3.2-3B_SRreal_bs4-s2_ILSR.1500.5248

## Resumen

webshop_Llama-3.2-3B_SRreal_bs4-s2_ILSR.1500.5248 es un checkpoint intermedio de un ajuste fino (fine-tuning) sobre meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus. No se trata de un modelo nuevo ni de un lanzamiento oficial: es un punto de control correspondiente al paso 1.500 de un calendario de entrenamiento de 5.248 pasos, dentro de un experimento de investigación denominado "imagined-experience" (repositorio github.com/patrickamadeus/imagined-experience, rama repro/srreal, brazo SRreal, ejecución srrws_s2).

El nombre del repositorio sugiere un entrenamiento orientado a tareas de tipo WebShop (entornos de compra simulada en la web, habituales en investigación sobre agentes y razonamiento multi-paso), aunque la model card no documenta explícitamente la tarea, el dataset ni la metodología. El modelo conserva la arquitectura y el tamaño del base: 3.606.752.256 parámetros reales según el índice de safetensors, pesos en formato safetensors y licencia Llama 3.2.

Su relevancia es limitada fuera del contexto del experimento: se publica únicamente como pesos (sin estado del optimizador, que permanece en la máquina de entrenamiento), con 0 descargas y 1 like en el momento de redactar esta ficha. Resulta útil para reproducibilidad y análisis de dinámicas de entrenamiento, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el base Llama 3.2 3B Instruct soporta 128.000 tokens) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors sin cuantizar) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Paso de entrenamiento | 1.500 de 5.248 |
| Tamano del repo | 7,2 GB |
| Descargas / likes | 0 / 1 |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Llama 3.2 3B Instruct: un transformer decoder-only denso con 3.606.752.256 parámetros, atención con RoPE, normalización RMSNorm y activación SwiGLU, sin mezcla de expertos. El checkpoint no introduce cambios estructurales; únicamente modifica los pesos mediante ajuste fino supervisado (o el método que emplee el experimento "imagined-experience", no detallado en la model card).

La información de entrenamiento disponible es mínima: se conoce el paso (1.500 de 5.248), el tamaño de batch aparente en el nombre (bs4-s2), el identificador de ejecución (srrws_s2), el brazo experimental (SRreal) y la rama del repositorio (repro/srreal). El directorio resume/ del repositorio contiene la configuración exacta de entrenamiento, los hashes del dataset y el commit de git, pero esos datos no se reproducen en la model card. No se documentan el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO u otra etapa de alineación posterior al ajuste fino.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del modelo base Llama 3.2 3B Instruct.
- Razonamiento y resolución de tareas de tipo agente, presumiblemente orientadas a entornos WebShop según el nombre del repositorio (no confirmado en la model card).
- Soporte de instrucciones y formato de chat del base Instruct.
- Capacidades multilingües: no documentadas para este checkpoint; las del base no se detallan en la información proporcionada.
- Tool calling / function calling: no documentado para este checkpoint.
- Modo thinking, visión o audio: no disponibles.
- El checkpoint representa un estado intermedio de entrenamiento, por lo que sus capacidades pueden diferir de las del modelo base final.

## Casos de uso

- Reproducibilidad de experimentos: cargar el checkpoint en el paso 1.500 para replicar curvas de entrenamiento o comparar estados intermedios dentro del proyecto imagined-experience.
- Investigación sobre ajuste fino: analizar cómo evolucionan los pesos y el comportamiento entre el paso 1.500 y el final del calendario de 5.248 pasos.
- Evaluación de agentes en entornos WebShop: probar el modelo en tareas de compra simulada si el entrenamiento estaba orientado a ese dominio, comparando su rendimiento con el del base Instruct.
- Estudio de olvido catastrófico: medir la degradación o preservación de capacidades generales del base tras 1.500 pasos de ajuste fino específico.
- Punto de partida para ajustes posteriores: usar los pesos como inicialización de nuevos experimentos de investigación, dado que la licencia Llama 3.2 lo permite con las restricciones de la licencia.
- Docencia y divulgación: ilustrar en un curso o blog cómo se publican checkpoints intermedios y qué información conviene acompañarlos (configuración, hashes, commit).
- No recomendado para producción: al ser un estado intermedio sin evaluación publicada, no es adecuado para despliegues reales de atención al cliente, generación de código u otras aplicaciones críticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB según longitud de contexto y batch.
- Cuantización a 8 bits: alrededor de 4 GB de pesos; a 4 bits: alrededor de 2 GB, más overhead.
- GPU recomendadas: A100, H100 o L40S para inferencia con contexto largo; RTX 4090 (24 GB) para fp16 con margen amplio; RTX 3090/4080 (16-24 GB) también suficientes en fp16.
- Cabe en GPU de consumo: sí, en RTX 4090, 4080, 3090 e incluso en tarjetas de 8 GB si se cuantiza a 4 u 8 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate; al ser un modelo Llama 3.2 estándar, es compatible con el ecosistema habitual.
- Latencia y throughput: no disponibles; no se han publicado mediciones para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRreal_bs4-s2_ILSR.1500.5248 | 3.606.752.256 | no disponible | llama3.2 | Hugging Face (0 descargas) | Checkpoint intermedio de investigación |
| meta-llama/Llama-3.2-3B-Instruct | 3.210 millones aprox. | 128.000 tokens | llama3.2 | Hugging Face (oficial) | Modelo base, alineado para instrucciones |
| Qwen2.5-3B-Instruct | 3.090 millones aprox. | 32.768 tokens (ampliable) | Apache 2.0 | Hugging Face | Alternativa con licencia permisiva |
| Phi-3.5-mini-instruct | 3.820 millones aprox. | 128.000 tokens | MIT | Hugging Face | Alternativa de Microsoft, licencia permisiva |

Los datos de los modelos comparativos son aproximados y proceden del conocimiento general de esos lanzamientos; no se han verificado contra fuentes en esta búsqueda. El checkpoint objeto de esta ficha no dispone de benchmarks que permitan una comparación de rendimiento real.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 1.500 de 5.248): su calidad puede ser inferior a la del modelo base final y no ha sido evaluado públicamente.
- No se documentan sesgos, pero al derivar de Llama 3.2 hereda los sesgos conocidos de ese modelo base.
- Riesgo de alucinación inherente a los modelos de 3B parámetros y acentuado por un ajuste fino sin evaluación publicada.
- No se especifican idiomas soportados ni comportamiento multilingüe para este checkpoint.
- La licencia llama3.2 impone restricciones de uso comercial y obligaciones de atribución ("Built with Llama"); es necesario revisar sus términos antes de cualquier uso.
- El estado del optimizador no se publica, por lo que no es posible reanudar el entrenamiento exactamente desde este punto sin la configuración de resume/.
- El repositorio tiene 0 descargas y 1 like: no hay evidencia de uso ni validación por parte de la comunidad.
- No apto para producción sin una evaluación exhaustiva previa.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRreal_bs4-s2_ILSR.1500.5248
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://llama.meta.com/llama3_2/license/
