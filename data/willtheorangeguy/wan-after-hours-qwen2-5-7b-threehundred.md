# willtheorangeguy/wan-after-hours-qwen2.5-7b-threehundred

## Resumen

WAN After Hours · threehundred es un adaptador QLoRA experimental publicado por el usuario willtheorangeguy, entrenado sobre el modelo base unsloth/Qwen2.5-7B-Instruct-bnb-4bit. Su objetivo es generar dialogos ficticios de dos presentadores de contenido tecnologico, imitando el formato de un programa de discusion tech. No es un modelo independiente: requiere cargar el tokenizador y los pesos del modelo base Qwen2.5-7B-Instruct junto con el adaptador PEFT incluido en el repositorio.

El adaptador se entreno durante una epoca sobre 397 intercambios etiquetados automaticamente, extraidos de 300 episodios. El autor advierte explicitamente de que las etiquetas y las ventanas de audio son imperfectas, de que el contenido generado es ficticio y de que no debe atribuirse a los presentadores reales. El repositorio ocupa 0,2 GB e incluye pesos en formato safetensors y una version alternativa del adaptador en GGUF para su uso con llama.cpp mediante la opcion --lora.

Su relevancia es limitada y de caracter experimental: se trata de un fine-tuning de nicho, sin metricas publicadas, sin licencia declarada y con cero descargas en el momento de la consulta. Resulta util como ejemplo de pipeline QLoRA sobre Qwen2.5-7B-Instruct y como caso de estudio de generacion de dialogo multi-turno con personajes fijos, pero no esta pensado para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA/QLoRA sobre Qwen2.5-7B-Instruct (transformer decoder-only) |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen2.5-7B-Instruct tiene 7,6 mil millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | El adaptador se distribuye en safetensors y GGUF; el base referenciado es bnb-4bit |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEFT) y GGUF (adaptador alternativo para llama.cpp) |

## Arquitectura y entrenamiento

El repositorio contiene un adaptador LoRA entrenado con QLoRA sobre unsloth/Qwen2.5-7B-Instruct-bnb-4bit, una version cuantizada en 4 bits del modelo Qwen2.5-7B-Instruct. El adaptador se aplica mediante la libreria PEFT y no modifica la arquitectura del modelo base: se limita a anadir matrices de bajo rango en las capas seleccionadas. La model card indica que se uso el tokenizador del modelo base y que el GGUF incluido es una codificacion alternativa del adaptador, no una capa adicional.

El entrenamiento consistio en una unica epoca sobre 397 intercambios etiquetados automaticamente a partir de 300 episodios de audio. El autor reconoce que las ventanas de audio y las etiquetas son imperfectas y que el conjunto de datos no se distribuye. No se documentan hiperparametros, rango del adaptador, composicion del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se describe ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto en ingles orientada a dialogos multi-turno con dos personajes fijos.
- Simulacion de discusiones de tematica tecnologica a partir de un tema y una lista de participantes indicados en el prompt.
- Control basico del formato de salida mediante instrucciones explicitas en el prompt (por ejemplo, "Write exactly six concise turns").
- Capacidad de razonamiento, codigo y matematicas heredada del modelo base Qwen2.5-7B-Instruct, aunque no evaluada en el adaptador.
- Soporte de tool calling y function calling: no documentado en la model card; el modelo base Qwen2.5-Instruct lo soporta, pero no hay evidencia de que el adaptador lo preserve.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales: ninguna declarada (sin modo thinking, vision ni audio).

## Casos de uso

- Generacion de guiones ficticios para podcasts tech: el adaptador recibe un tema y una lista de presentadores y produce turnos de conversacion concisos, util para prototipar formatos de programa antes de grabar.
- Creacion de contenido de entretenimiento o parodia: permite generar dialogos de dos presentadores sobre temas de hardware o software, con la advertencia de que el resultado es ficticio y no debe atribuirse a personas reales.
- Prototipado de sistemas de dialogo multi-personaje: sirve como ejemplo de como un adaptador LoRA sobre Qwen2.5-7B-Instruct puede especializarse en un formato conversacional concreto sin reentrenar el modelo completo.
- Investigacion sobre fine-tuning QLoRA de bajo coste: el repositorio documenta un pipeline minimo (397 intercambios, una epoca) que puede reproducirse o adaptarse a otros dominios.
- Generacion de datos sinteticos de conversacion: los dialogos producidos pueden usarse como borradores para aumentar datasets de dialogo, siempre que se revise manualmente la calidad y se filtren fragmentos memorizados.
- Demostraciones educativas de PEFT y llama.cpp: el adaptador en GGUF permite ilustrar la carga de un LoRA sobre un modelo base cuantizado con la opcion --lora de llama.cpp.
- Pruebas de evaluacion de memorizacion: el autor recomienda comprobar si el modelo reproduce frases memorizadas del material original, lo que convierte al adaptador en un caso practico para estudiar fuga de datos en fine-tunings pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador. El modelo base referenciado (Qwen2.5-7B-Instruct en bnb-4bit) requiere aproximadamente 5-6 GB de VRAM en 4 bits, mas el pequeno sobrecoste del adaptador LoRA.
- GPU recomendadas: no documentadas por el autor. Por el tamano del modelo base, cabria en GPUs consumer como RTX 3060 de 12 GB, RTX 4070, RTX 4080 o RTX 4090 en cuantizacion 4 bits; en entornos de servidor, A100 o H100.
- Compatibilidad con GPU consumer: si, siempre que se use el modelo base cuantizado en 4 bits o en GGUF.
- Opciones de despliegue: PEFT con transformers (cargando el modelo base y el adaptador), llama.cpp con el adaptador GGUF mediante --lora, y potencialmente otras herramientas compatibles con LoRA sobre Qwen2.5-7B-Instruct.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WAN After Hours · threehundred (este adaptador) | Adaptador sobre 7,6 mil millones | No disponible | Sin benchmarks publicados | No disponible | Hugging Face, 0 descargas |
| Qwen2.5-7B-Instruct (modelo base) | 7,6 mil millones | 128 000 tokens (segun documentacion de Qwen) | Benchmarks publicados por Qwen | Apache 2.0 (segun documentacion de Qwen) | Amplia |
| unsloth/Qwen2.5-7B-Instruct-bnb-4bit | 7,6 mil millones (4 bits) | Heredado de Qwen2.5-7B-Instruct | No documentado en la informacion disponible | No disponible en la informacion proporcionada | Hugging Face |

No se dispone de informacion sobre otros adaptadores comparables de dialogo de dos presentadores. La comparativa se limita al modelo base y a la version cuantizada referenciada.

## Limitaciones y advertencias

- El adaptador genera contenido ficticio que puede ser inexacto o reproducir fragmentos de dialogo grabado; el autor advierte de que no debe atribuirse a los presentadores reales.
- Riesgo de memorizacion: la model card recomienda revisar el texto generado en busca de frases memorizadas antes de compartirlo.
- Calidad de datos limitada: las etiquetas y las ventanas de audio se generaron automaticamente y son imperfectas; el conjunto de datos no se distribuye.
- Entrenamiento muy reducido (397 intercambios, una epoca), lo que limita la generalizacion y favorece el sobreajuste al formato.
- Licencia no disponible: no se especifican condiciones de uso comercial, por lo que no se recomienda su uso en produccion sin aclaracion previa.
- Idioma limitado al ingles.
- No es un modelo autonomo: requiere el modelo base Qwen2.5-7B-Instruct y su tokenizador; el GGUF incluido es solo el adaptador.
- Sin benchmarks ni evaluaciones publicadas que permitan estimar su rendimiento frente al modelo base.
- Cero descargas y cero likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/willtheorangeguy/wan-after-hours-qwen2.5-7b-threehundred
- Modelo base referenciado: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct-bnb-4bit
- Modelo Qwen2.5-7B-Instruct (referencia del base): https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
