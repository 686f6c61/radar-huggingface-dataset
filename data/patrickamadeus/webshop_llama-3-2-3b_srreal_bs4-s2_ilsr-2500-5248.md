# patrickamadeus/webshop_Llama-3.2-3B_SRreal_bs4-s2_ILSR.2500.5248

## Resumen

webshop_Llama-3.2-3B_SRreal_bs4-s2_ILSR.2500.5248 es un checkpoint de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El nombre del repositorio codifica el experimento: un entrenamiento sobre el entorno WebShop (tareas de compra en tienda web simulada), con un brazo experimental denominado SRreal, batch size 4 y step 2, y un esquema de entrenamiento por refuerzo etiquetado como ILSR. Se trata, por tanto, de un artefacto de investigación más que de un modelo listo para producción.

El checkpoint corresponde al paso 2.500 de un total de 5.248 pasos planificados, es decir, el entrenamiento se detuvo aproximadamente a mitad de su programación. El autor conserva el estado del optimizador fuera del repositorio y únicamente publica los pesos junto con un directorio `resume/` que contiene la configuración exacta de entrenamiento, los hashes del dataset y el commit de git, lo que facilita la reproducibilidad del experimento.

Por su naturaleza, el modelo hereda la arquitectura y el conocimiento base de Llama 3.2 3B Instruct, pero su comportamiento está especializado (o en proceso de especialización) hacia tareas de interacción con entornos web y toma de decisiones secuenciales. Es relevante para quienes investigan agentes basados en modelos de lenguaje aplicados a entornos tipo WebShop y para quienes quieran reproducir o continuar el entrenamiento publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (la del modelo base es 131.072 tokens, no confirmada en este checkpoint) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF o AWQ) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint parte de Llama 3.2 3B Instruct, un transformer decoder-only denso con 3.606.752.256 parámetros según los pesos publicados. No se introduce ninguna modificación arquitectónica conocida: el ajuste se realiza sobre los pesos del modelo base. El entrenamiento se ejecuta sobre el entorno WebShop, un benchmark de compras en línea en el que un agente debe navegar por una tienda web simulada, buscar productos y completar una compra a partir de una instrucción en lenguaje natural. El identificador del experimento (SRreal, ILSR) sugiere una variante de aprendizaje por refuerzo o de aprendizaje por imitación con señal de recompensa, aunque la model card no detalla el algoritmo.

La información disponible es escasa en cuanto a datos de entrenamiento: no se indica el número de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO adicionales. El autor sí documenta que el checkpoint se tomó en el paso 2.500 de una programación de 5.248 pasos, con batch size 4 y semilla 2, y que el directorio `resume/` contiene la configuración exacta, los hashes del dataset y el commit de git del repositorio github.com/patrickamadeus/imagined-experience (rama repro/srreal). El estado del optimizador no se publica, por lo que no es posible reanudar el entrenamiento exactamente desde este checkpoint sin acceso a la máquina de entrenamiento original.

## Capacidades

- Generación de texto y razonamiento en lenguaje natural, heredados del modelo base Llama 3.2 3B Instruct.
- Interacción con entornos web simulados orientada a tareas de compra (WebShop): búsqueda de productos, selección de artículos y finalización de la compra.
- Toma de decisiones secuenciales multi-paso, propia de un agente que actúa sobre un entorno.
- Soporte de instrucciones en formato chat (hereda la plantilla de Llama 3.2 Instruct).
- Capacidades multilingües: no documentadas específicamente para este checkpoint.
- Tool calling / function calling: no documentado en la model card; el modelo base lo soporta parcialmente, pero no se garantiza tras el ajuste.
- Modo de razonamiento extendido (thinking mode): no disponible.
- Visión o audio: no disponible (el modelo base es solo texto).

## Casos de uso

- Investigación en agentes para WebShop: el modelo puede evaluarse directamente en el benchmark WebShop para medir la tasa de éxito en tareas de compra, comparando el efecto del ajuste frente al modelo base.
- Reproducción de experimentos de aprendizaje por refuerzo: gracias al directorio `resume/` con configuración, hashes y commit, un investigador puede replicar las condiciones del entrenamiento y analizar la curva de aprendizaje hasta el paso 2.500.
- Estudio de la degradación por entrenamiento parcial: al ser un checkpoint intermedio (paso 2.500 de 5.248), permite analizar cómo evoluciona el comportamiento del agente a mitad del entrenamiento frente a un checkpoint final.
- Generación de trayectorias de interacción para entornos simulados: el modelo puede producir secuencias de acciones (búsquedas, clics, selección) que sirvan como datos sintéticos para entrenar otros agentes.
- Evaluación comparativa de variantes de ajuste: al existir un brazo experimental identificado (SRreal) y una rama de reproducción, sirve para comparar contra otras variantes del mismo proyecto.
- Prototipado de asistentes de compra en entornos controlados: en un sandbox de tienda web, el modelo puede probarse como agente de atención al cliente o de recomendación de productos antes de llevar la lógica a producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomienda al menos 10-12 GB de VRAM para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB de pesos, con margen adicional para el contexto.
- VRAM estimada en cuantización de 4 bits: alrededor de 2,5 GB de pesos; cabe en GPUs de consumo con 6-8 GB.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluación a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia cómoda en fp16; RTX 3060 12 GB o superiores para cuantización 4/8 bits.
- Cabe en GPU de consumo: sí, en cuantización 4 u 8 bits; en fp16 requiere al menos 12 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp (tras convertir a GGUF, no publicado), Ollama (tras conversión), transformers con accelerate.
- Latencia y throughput: no disponibles; dependen del hardware y del backend elegido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRreal (este) | 3,6 B | no disponible | Agente WebShop (checkpoint parcial) | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 131.072 tokens | Instrucciones generales | llama3.2 | Hugging Face, ampliamente usado |
| Modelos de agente WebShop publicados (p. ej. variantes de ALFWorld/WebShop) | variable (1-7 B) | variable | Agente de entornos web | variable | Repositorios de investigación |

La comparación directa con alternativas es limitada porque no existen resultados de benchmarks publicados para este checkpoint y porque los modelos de agente WebShop suelen publicarse como artefactos de investigación sin evaluación estandarizada. El modelo base Llama 3.2 3B Instruct es el punto de referencia natural en cuanto a tamaño y licencia.

## Limitaciones y advertencias

- Checkpoint intermedio: solo se completó el 47,6 % del entrenamiento previsto (2.500 de 5.248 pasos), por lo que el comportamiento puede estar a medio converger.
- Sin evaluación publicada: no hay benchmarks, métricas de éxito en WebShop ni comparaciones con el modelo base, lo que impide conocer su rendimiento real.
- Riesgo de alucinación: heredado del modelo base y potencialmente agravado por el ajuste parcial sobre un dominio estrecho.
- Sesgos: no documentados; se presumen los del modelo base Llama 3.2, sin análisis adicional por parte del autor.
- Idiomas: no se especifican los idiomas soportados tras el ajuste; el entrenamiento en WebShop probablemente se realizó en inglés.
- Licencia: Llama 3.2 Community License, con restricciones de uso comercial (límite de 700 millones de usuarios mensuales y obligaciones de atribución); conviene revisar los términos antes de cualquier uso en producción.
- Estado del optimizador no publicado: no es posible reanudar el entrenamiento exactamente desde este checkpoint sin acceso a la máquina original.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la validación comunitaria.
- No apto para producción sin evaluación previa: es un artefacto de investigación, no un modelo validado para despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRreal_bs4-s2_ILSR.2500.5248
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
- Benchmark WebShop: no disponible en la informacion proporcionada
