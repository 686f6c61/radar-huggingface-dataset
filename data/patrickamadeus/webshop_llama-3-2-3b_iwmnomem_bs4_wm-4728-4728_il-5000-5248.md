# patrickamadeus/webshop_Llama-3.2-3B_IWMnomem_bs4_WM.4728.4728_IL.5000.5248

## Resumen

webshop_Llama-3.2-3B_IWMnomem_bs4_WM.4728.4728_IL.5000.5248 es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint intermedio de un entrenamiento más largo: concretamente, los pesos corresponden al paso 5.000 de un calendario de 5.248 pasos, dentro de una ejecución experimental identificada como NR_RUN=srrwsabnomem, brazo IWM, rama repro/srreal del repositorio github.com/patrickamadeus/imagined-experience. El nombre del modelo codifica los hiperparámetros principales del experimento (batch size 4, ventana de memoria WM.4728.4728, longitud de instrucción IL.5000.5248) y el prefijo "webshop" sugiere que el entrenamiento se ha realizado sobre el entorno WebShop, un benchmark de agentes para compras web.

El modelo hereda la arquitectura y el tokenizador de Llama 3.2 3B Instruct, un transformer denso de aproximadamente 3.606 millones de parámetros con licencia Llama 3.2. No se trata de un modelo de propósito general publicado con una model card descriptiva, sino de un artefacto de investigación: el autor solo publica los pesos, mientras que el estado del optimizador, la configuración exacta, los hashes del dataset y el commit de git se conservan en el directorio `resume/` del repositorio. Esto lo convierte en material útil para reproducir experimentos de ajuste fino orientados a agentes, no en un modelo listo para producción.

Su relevancia es, por tanto, acotada y fundamentalmente académica: permite inspeccionar cómo evoluciona un Llama 3.2 3B Instruct cuando se entrena con un objetivo de "imagined experience" (experiencia imaginada) sobre tareas de agente en WebShop. Dado que las descargas y los "likes" son cero y que la model card no documenta capacidades, idiomas ni benchmarks, cualquier evaluación de su calidad debe hacerse de forma empírica por parte de quien lo descargue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (hereda de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (se hereda la de Llama 3.2 3B Instruct, 128.000 tokens, aunque no se confirma en la model card) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en precision original) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Paso de entrenamiento | 5.000 de 5.248 |
| Tamano del repositorio | 7,2 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint meta-llama/Llama-3.2-3B-Instruct, que emplea la arquitectura transformer densa de la familia Llama 3.2 con atención por grupos (GQA) y RoPE. No se introduce ninguna modificación arquitectónica conocida: el autor no documenta cambios en la atención, en el tokenizador ni en la cabeza de salida. El número de parámetros (3.606.752.256) coincide con el del modelo base, lo que confirma que no se han añadido módulos nuevos ni se ha expandido el vocabulario.

Respecto al entrenamiento, la información disponible es mínima y procede del nombre del modelo y de una única frase de la model card. El identificador indica un batch size de 4 (`bs4`), una ejecución denominada `srrwsabnomem` con brazo `IWM` (probablemente "imagined world model" o "imagined experience"), y una rama `repro/srreal` del repositorio `patrickamadeus/imagined-experience`. El checkpoint corresponde al paso 5.000 de 5.248, es decir, un estado casi final pero no el definitivo. El prefijo `webshop` apunta a que el dataset de entrenamiento son trayectorias del entorno WebShop. No se especifican el número total de tokens, la composición del dataset, ni si se aplicaron fases de RLHF, DPO o preferencias. Tampoco se detalla la innovación técnica del método "imagined experience", más allá de lo que sugiere el nombre del repositorio.

## Capacidades

- Generación de texto y razonamiento: hereda las capacidades del Llama 3.2 3B Instruct subyacente, aunque el ajuste fino sobre WebShop puede haber desplazado la distribución hacia tareas de agente.
- Razonamiento multi-paso orientado a agentes: el entrenamiento sobre WebShop sugiere familiaridad con secuencias de acciones, observaciones y recompensas en un entorno de compras.
- Seguimiento de instrucciones: se parte de un modelo Instruct, por lo que conserva el formato de chat de Llama 3.2.
- Tool calling / function calling: no documentado explícitamente en la model card; el modelo base lo soporta de forma parcial, pero no hay garantía tras el ajuste fino.
- Capacidades multilingües: no disponibles; no se documenta ningún idioma.
- Modo "thinking": no disponible; no se mencionan etiquetas think ni modos de razonamiento explícito.
- Visión, audio u otras modalidades: no disponibles; el modelo es solo de texto.

## Casos de uso

- Investigación en aprendizaje por refuerzo con agentes: el checkpoint permite reproducir y analizar el efecto del método "imagined experience" sobre WebShop, comparando el paso 5.000 con el modelo base y con el checkpoint final.
- Evaluación de agentes de compra web: se puede desplegar en el entorno WebShop para medir tasas de éxito, número de pasos y recompensa acumulada, siempre que se reconstruya el pipeline del repositorio del autor.
- Estudio de degradación por ajuste fino: al ser un checkpoint intermedio, sirve para analizar cómo cambia la perplejidad y la capacidad de seguir instrucciones generales a medida que avanza el entrenamiento.
- Generación de trayectorias sintéticas: el modelo puede producir secuencias de acciones y observaciones plausibles en dominios de comercio electrónico, útiles para aumentar datasets de agentes.
- Baseline en experimentos de memoria y contexto: el sufijo `WM.4728.4728` sugiere una ventana de memoria concreta; el modelo puede usarse como referencia en estudios sobre memoria en agentes.
- Pruebas de infraestructura de despliegue: por su tamaño (3,6B parámetros), es adecuado para validar pipelines de vLLM, TGI o llama.cpp en entornos de investigación antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: en torno a 4 GB de pesos, con un total práctico de 5-6 GB.
- VRAM estimada en cuantización de 4 bits (GGUF Q4): alrededor de 2,2 GB de pesos, con un total práctico de 3-4 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX A6000 para inferencia en precisión completa y lotes grandes; RTX 4090, RTX 3090, RTX 4080 o RTX 4070 Ti para fp16 con contexto moderado.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en fp16 y en tarjetas con 4-6 GB si se cuantiza a 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate. Al ser un safetensors de Llama 3.2, es compatible con las herramientas estándar, aunque requerirá convertir a GGUF para llama.cpp/Ollama.
- Latencia y throughput: no disponibles; no se han publicado mediciones. Como referencia orientativa de la familia Llama 3.2 3B, en una RTX 4090 en fp16 se pueden esperar decenas de tokens por segundo, pero no se confirma para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_IWMnomem (este) | 3,6B | no disponible | llama3.2 | Hugging Face, 0 descargas | Checkpoint de investigación en el paso 5.000/5.248 |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128.000 tokens | llama3.2 | Hugging Face, ampliamente usado | Modelo base oficial, con model card completa y benchmarks |
| Qwen2.5-3B-Instruct | 3,1B | 32.768 tokens (ampliable) | Apache 2.0 | Hugging Face | Alternativa permisiva con buen rendimiento en código y multilingüe |
| Gemma-2-2B-it | 2,6B | 8.192 tokens | Gemma Terms of Use | Hugging Face | Modelo pequeño de Google con licencia restrictiva |

La comparación directa con estos modelos es limitada: este checkpoint no documenta benchmarks ni idiomas, y su utilidad está ligada al experimento concreto para el que fue entrenado. Frente al Llama 3.2 3B Instruct oficial, la diferencia principal es el ajuste fino sobre WebShop y la falta de documentación; frente a Qwen2.5-3B-Instruct, la licencia Llama 3.2 es más restrictiva que Apache 2.0.

## Limitaciones y advertencias

- Model card incompleta: no se documentan idiomas, contexto, benchmarks, datos de entrenamiento ni limitaciones, lo que impide evaluar su calidad sin pruebas empíricas.
- Checkpoint intermedio: corresponde al paso 5.000 de 5.248, no al modelo final; puede presentar un rendimiento inferior al del checkpoint completo.
- Riesgo de sobreajuste a WebShop: el ajuste fino sobre un único entorno de agente puede degradar capacidades generales de conversación e instrucciones.
- Sesgos: no documentados; al heredar de Llama 3.2 3B Instruct, arrastra los sesgos del modelo base y de los datos de ajuste, que no se especifican.
- Alucinación: no evaluada; en tareas de agente, el modelo puede generar acciones o observaciones inventadas.
- Licencia Llama 3.2: impone restricciones de uso comercial, obligaciones de atribución ("Built with Llama") y límites en el número de usuarios mensuales para ciertos usos; es necesario revisar los términos completos antes de cualquier despliegue en producción.
- Sin soporte del autor: cero descargas y cero "likes" indican que no hay comunidad ni mantenimiento; los problemas de reproducibilidad recaen en el usuario.
- Estado del optimizador no incluido: no se puede reanudar el entrenamiento desde este repositorio sin acceso a la máquina original.
- Idiomas: al no documentarse, no se garantiza un comportamiento correcto fuera del inglés, idioma predominante en WebShop.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMnomem_bs4_WM.4728.4728_IL.5000.5248
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del autor (según la model card): https://github.com/patrickamadeus/imagined-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Entorno WebShop (referencia del dominio de entrenamiento): https://webshop-pnlp.github.io/
