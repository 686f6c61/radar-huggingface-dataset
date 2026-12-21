# yen01/ZA4309-Qwen3-1.7B-LoRA

## Resumen

ZA4309-Qwen3-1.7B-LoRA es un adaptador LoRA (Low-Rank Adaptation) desarrollado por Ain Aji (24B9001) y publicado bajo el usuario yen01, construido sobre el modelo base Qwen/Qwen3-1.7B. Se trata de un ajuste fino supervisado (SFT) orientado a razonamiento matematico de multiples pasos, entrenado con el conjunto de datos GSM8K (7.099 ejemplos de problemas de aritmetica escolar). El proyecto se enmarca en la asignatura ZA4309 Emerging Technology for AI, con el titulo "Optimising Multi-Step Mathematical Reasoning in Large Language Models".

El adaptador no modifica los pesos originales del modelo base: introduce matrices entrenables de bajo rango en componentes seleccionados, lo que reduce drasticamente el coste computacional del ajuste fino. El entrenamiento se realizo en Google Colab con una GPU NVIDIA Tesla T4, lo que subraya su caracter de experimento academico de bajo presupuesto. El adaptador fue evaluado con dos benchmarks de razonamiento matematico: GSM8K y MATH-500.

Su relevancia radica en demostrar como un adaptador ligero puede especializar un modelo de 1.7B parametros en una tarea concreta con recursos muy limitados. Es un artefacto de investigacion experimental, no un modelo listo para produccion, y debe cargarse siempre junto al modelo base Qwen3-1.7B mediante PEFT y Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) sobre transformer causal autorregresivo Qwen3-1.7B |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3-1.7B tiene 1.7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-1.7B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | No disponible de forma explicita; la model card remite a la licencia original de Qwen3 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-1.7B, un transformer causal autorregresivo. La tecnica LoRA congela los pesos preentrenados e introduce matrices de bajo rango entrenables en componentes seleccionados del modelo, reduciendo el numero de parametros entrenables y los requisitos de computo. El ajuste se realizo mediante Supervised Fine-Tuning (SFT) sobre el split de entrenamiento de GSM8K, con 7.099 ejemplos de problemas matematicos verbales de nivel escolar que requieren varios pasos de razonamiento.

Los datos se preprocesaron y formatearon para SFT, emparejando cada pregunta con su solucion para que el modelo aprenda a generar respuestas matematicas estructuradas con pasos intermedios. El entrenamiento se ejecuto en Google Colab con una NVIDIA Tesla T4. La model card no detalla hiperparametros de LoRA (rango, alpha, modulos objetivo), tasa de aprendizaje, numero de epocas ni composicion exacta del dataset mas alla de GSM8K.

## Capacidades

- Generacion de texto conversacional en formato chat (pipeline text-generation, etiqueta conversational).
- Razonamiento matematico de multiples pasos sobre problemas verbales de aritmetica escolar.
- Generacion de soluciones paso a paso con pasos intermedios de razonamiento.
- Calculos numericos basicos y resolucion de problemas de tipo GSM8K.
- Ajuste fino adicional y experimentacion con PEFT sobre el adaptador.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.
- Capacidad multilingue no documentada; la model card indica solo ingles.

## Casos de uso

- Investigacion academica en razonamiento matematico: el adaptador sirve como punto de partida para estudiar como el SFT con LoRA afecta al rendimiento en problemas verbales de varios pasos, comparando el modelo ajustado con el base Qwen3-1.7B en GSM8K y MATH-500.
- Experimentos de ajuste fino eficiente en parametros: permite reproducir un flujo completo de LoRA + SFT con recursos de una sola GPU T4, util para docencia y prototipado de tecnicas PEFT.
- Evaluacion comparativa de adaptadores: puede integrarse en pipelines de evaluacion que midan la mejora sobre el modelo base en tareas de aritmetica escolar, con verificacion independiente de cada respuesta.
- Generacion de explicaciones paso a paso para problemas escolares: el modelo produce soluciones estructuradas con pasos intermedios, adecuado como borrador pedagogico que un docente revisa antes de usarlo.
- Banco de pruebas de alucinacion en matematicas: al ser un modelo experimental, es util para estudiar tasas de error en calculos intermedios y respuestas finales incorrectas en un dominio acotado.
- Base para futuros ajustes: el adaptador puede servir como inicializacion para experimentos posteriores de razonamiento matematico o para combinar con otros adaptadores LoRA en investigacion sobre composicion de adaptadores.

## Benchmarks y rendimiento

La model card indica que el adaptador fue evaluado con GSM8K y MATH-500, pero no publica los valores numericos obtenidos en la informacion disponible.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base Qwen3-1.7B en float16 requiere aproximadamente 3,4 GB solo para pesos, mas memoria para el adaptador y el contexto (estimacion orientativa, no confirmada en la informacion proporcionada).
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA Tesla T4; para inferencia, cualquier GPU con al menos 4-8 GB de VRAM deberia ser suficiente segun la cuantizacion (estimacion orientativa).
- Cabe en GPU de consumo: si, previsiblemente en tarjetas consumer con 6-8 GB o mas, aunque no se documenta en la model card.
- Opciones de despliegue: Transformers + PEFT (metodo documentado en la model card); no se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZA4309-Qwen3-1.7B-LoRA | Adaptador LoRA sobre 1.7B | No disponible | SFT con GSM8K para razonamiento matematico | No disponible (remite a Qwen3) | Hugging Face (33 descargas) |
| Qwen/Qwen3-1.7B (modelo base) | 1.7B | No disponible en esta ficha | Modelo generalista preentrenado | Licencia Qwen3 | Hugging Face |
| Adaptadores LoRA similares para GSM8K | No disponible | No disponible | SFT con GSM8K | No disponible | No disponible |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Puede producir calculos incorrectos, pasos intermedios inconsistentes o respuestas finales erroneas, segun advierte la propia model card.
- El rendimiento esta limitado por el dataset de entrenamiento (solo GSM8K), la arquitectura, la configuracion de ajuste y el entorno computacional.
- Solo se ha evaluado en GSM8K y MATH-500; su comportamiento en otros dominios matematicos y tareas de razonamiento mas complejas no se ha investigado.
- No debe usarse como sustituto de verificacion matematica profesional ni de software matematico especializado.
- No debe ser la unica fuente de respuestas en aplicaciones matematicas, cientificas o de ingenieria de alto riesgo.
- La licencia no esta declarada de forma explicita en el repositorio; la model card remite a la licencia original de Qwen3, por lo que conviene verificar las condiciones de uso comercial del modelo base antes de desplegarlo.
- Idioma limitado al ingles segun la model card.
- Es un modelo de investigacion experimental, no un sistema fiable de resolucion de problemas matematicos.
- No se documentan hiperparametros de entrenamiento ni datos de cuantizacion, lo que dificulta la reproducibilidad.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/yen01/ZA4309-Qwen3-1.7B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Proyecto: ZA4309 Emerging Technology for AI (sin URL adicional en la informacion proporcionada)
