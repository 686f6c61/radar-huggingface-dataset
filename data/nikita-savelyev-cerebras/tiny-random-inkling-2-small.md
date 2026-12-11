# nikita-savelyev-cerebras/tiny-random-inkling-2-small

## Resumen

Tiny random Inkling 2 Small es un checkpoint de depuracion publicado por el usuario nikita-savelyev-cerebras. No es un modelo entrenado: se trata de una inicializacion aleatoria de pesos generada con las semillas 17 y 23 sobre la arquitectura del modelo thinkingmachines/Inkling-2-Small. Su proposito es servir de banco de pruebas para validar la carga de modelos, la calibracion y los flujos de cuantizacion sin incurrir en el coste de cargar el checkpoint original completo.

El modelo conserva la estructura arquitectonica del Inkling-2-Small (capas con atencion deslizante y global, mezcla de expertos enrutados y una torre de vision reducida) pero con dimensiones minimas: 16 dimensiones de estado oculto, cinco capas de texto y seis expertos enrutados. El total de parametros reales segun safetensors es de 6.453.683, lo que permite cargarlo en cualquier entorno con recursos minimos.

Es relevante exclusivamente como herramienta de ingenieria: permite comprobar que un pipeline de transformers, un proceso de calibracion o una rutina de cuantizacion funciona correctamente antes de aplicarlo a modelos reales. No debe utilizarse para inferencia util, ya que sus pesos son aleatorios y no ha recibido entrenamiento alguno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion deslizante y global, mezcla de expertos (MoE) y torre de vision |
| Parametros totales | 6.453.683 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el checkpoint se distribuye sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura replica la del modelo base Inkling-2-Small: cinco capas de texto que combinan atencion deslizante y atencion global, un estado oculto de 16 dimensiones, seis expertos enrutados y una torre de vision de dimensiones reducidas. Esta configuracion conserva la topologia de atencion y de enrutamiento de expertos del modelo original, pero con tamanos minimos para que el checkpoint sea barato de cargar y de inspeccionar.

No ha habido entrenamiento. Los pesos se han generado aleatoriamente con las semillas 17 y 23, y el autor indica explicitamente que el modelo no esta entrenado para inferencia util. El tokenizador, la plantilla de chat y los ficheros de procesador provienen de thinkingmachines/Inkling-2-Small en la revision 885d78bfca61a7e9a498e33cfa7ad35850533b8c; no se incluyen pesos del modelo fuente ni metadatos de cuantizacion. Requiere Transformers 5.23 o superior para cargarse.

## Capacidades

- Carga y ejecucion de la topologia completa del modelo base con fines de depuracion.
- Validacion de pipelines de calibracion y cuantizacion sobre una arquitectura MoE con atencion mixta.
- Verificacion de la integracion del procesador image-text-to-text y de la plantilla de chat heredados del modelo base.
- Pruebas de carga en Transformers 5.23 o superior.
- No dispone de capacidades reales de generacion de texto, razonamiento, codigo, matematicas ni vision: los pesos son aleatorios.
- No soporta tool calling, agentes ni razonamiento multi-paso de forma funcional.

## Casos de uso

- Pruebas de humo en CI/CD: cargar el checkpoint en un job automatizado para verificar que la version de Transformers y las dependencias del pipeline image-text-to-text funcionan antes de desplegar el modelo real.
- Validacion de rutinas de cuantizacion: ejecutar el proceso de calibracion sobre este checkpoint para comprobar que las herramientas manejan correctamente la estructura de expertos enrutados y atencion mixta sin consumir recursos del modelo completo.
- Depuracion de carga de safetensors: inspeccionar el mapeo de pesos y las claves del state dict para detectar incompatibilidades entre versiones de la libreria.
- Desarrollo de herramientas de perfilado: medir tiempos de carga, uso de memoria y comportamiento del grafo de computacion en un entorno de bajo coste.
- Pruebas de integracion del procesador multimodal: verificar que el tokenizador, la plantilla de chat y el procesador de imagen funcionan de extremo a extremo con la arquitectura del modelo base.
- Formacion de equipos: servir de ejemplo minimo para que desarrolladores nuevos entiendan la estructura de un modelo MoE multimodal sin necesidad de descargar checkpoints de gran tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa, dado el tamano de 6,45 millones de parametros.
- GPU recomendadas: cualquier GPU consumer o integrada con al menos 1 GB de memoria; tambien funciona en CPU.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 3050, RTX 4090, etc.) y en entornos sin GPU.
- Opciones de despliegue: Transformers 5.23 o superior; no se ha validado con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; al ser un modelo de depuracion no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny-random-inkling-2-small | 6.453.683 | no disponible | Depuracion de carga y cuantizacion | apache-2.0 | Hugging Face |
| thinkingmachines/Inkling-2-Small | no disponible | no disponible | Modelo base multimodal real | no disponible | Hugging Face |
| Otros checkpoints tiny-random de la comunidad | variable | no disponible | Depuracion | variable | Hugging Face |

No se dispone de datos de rendimiento del modelo base ni de otros checkpoints de depuracion comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Los pesos son aleatorios: el modelo no produce salidas coherentes y no debe usarse para inferencia real.
- No ha recibido entrenamiento ni ajuste por RLHF/DPO; no tiene capacidades linguisticas ni multimodales funcionales.
- No se han publicado datos sobre sesgos, alucinacion o comportamiento multilingue porque el modelo no esta entrenado.
- La licencia apache-2.0 permite uso comercial del artefacto, pero al no ser un modelo funcional su valor comercial es nulo.
- Requiere Transformers 5.23 o superior; versiones anteriores pueden fallar al cargar la arquitectura.
- No incluye pesos del modelo fuente ni metadatos de cuantizacion; no sirve para evaluar la calidad del Inkling-2-Small original.
- El tokenizador y el procesador se heredan del modelo base, por lo que su comportamiento depende de la revision indicada.

## Enlaces

- Hugging Face: https://huggingface.co/nikita-savelyev-cerebras/tiny-random-inkling-2-small
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Revision del modelo base citada: 885d78bfca61a7e9a498e33cfa7ad35850533b8c
