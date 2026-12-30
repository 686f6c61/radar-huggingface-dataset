# robrrrrt/Muse-Glimmer-1.5-30B-oQ4e

## Resumen

Muse-Glimmer-1.5-30B-oQ4e es una cuantizacion mixta en 4 bits de Muse-Glimmer-1.5-30B, un modelo de generacion de texto de aproximadamente 27.855B parametros logicos, desarrollado originalmente por meta-models y redistribuido cuantizado por el usuario robrrrrt usando la herramienta oQ de oMLX. El checkpoint reduce el peso original en bfloat16 a un formato compatible con MLX para Apple Silicon, con un promedio efectivo de 4.801 bits por peso y un tamano de repo de 16.7 GB.

La relevancia de esta ficha radica en que permite ejecutar un modelo de casi 28B en Macs con 36 GB o mas de memoria unificada, incluyendo contexto largo de hasta 1024K tokens en equipos de 48 GB o superiores. Ademas, el autor publica mediciones reales de carga, velocidad de decodificacion y soporte de tool calling en un Apple M5 Max, lo que facilita la evaluacion practica antes de desplegarlo.

No se trata de un modelo multimodal ni de un modelo nuevo entrenado desde cero: es una conversion cuantizada de un checkpoint de texto, sin torre de vision ni audio, y sin cabeza MTP en el origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible; se infiere de los tensores del repo que es un transformer de tipo MoE (menciona "shared experts" y expertos en la distribucion de bits) |
| Parametros totales | 27.855B parametros logicos en el checkpoint cuantizado; el alcance del recuento no esta verificado |
| Parametros activos | No disponible |
| Longitud de contexto | 1024K tokens (limite del modelo); en Macs de 36 GB, 406K-623K segun el limite de memoria GPU de macOS |
| Tipos de cuantizacion | Mixta en 4, 5, 6 y 8 bits con grupo 64 (afina), mas un porcentaje minimo en BF16; promedio efectivo de 4.801 bits/peso |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (afines por grupo 64); libreria `mlx` |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del modelo base meta-models/Muse-Glimmer-1.5-30B (revision `4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa`, pesos en bfloat16). El proceso se realizo con oMLX (v0.8.10.dev1) y su cuantizador oQe en modo afin, ejecutado desde el codigo fuente en un Apple M5 Max de 48 GB con MLX 0.33.0. La calibracion uso 128 muestras de 512 tokens para la matriz de importancia, aplicada a los 417 tensores cuantizados (incluida la cabeza de salida), y 240 muestras de 512 tokens para el refinado oQe, con una reduccion del error Hessiano reportada del 7.6%.

La distribucion de bits es heterogenea: el 80.209% de los pesos logicos (22.342B) esta en 4 bits afin con grupo 64; el 9.624% (2.681B) en 5 bits; el 10.138% (2.824B) en 6 bits; y solo el 0.024% (0.007B) en 8 bits, mas el 0.005% en BF16. El almacenamiento total de tensores es de 15.567 GiB, repartido en 87.9% para atencion, shared experts y otras capas, y 12.1% para embeddings y cabeza de salida. No se incluye cabeza MTP, y el checkpoint es solo de texto.

## Capacidades

- Generacion de texto conversacional en ingles y otros idiomas (no se especifica la lista).
- Tool calling y function calling: el autor reporto un ciclo completo de llamada, resultado y respuesta final a traves del servidor oMLX.
- Separacion entre razonamiento y respuesta final: la salida del modelo permite distinguir el bloque de razonamiento del contenido, aunque la model card no detalla el mecanismo (no se referencian etiquetas think concretas).
- Razonamiento de varios pasos y generacion de codigo: se probo con una peticion de codigo de 1200 tokens, aunque sin benchmark de calidad.
- Decodificacion especulativa opcional con un drafter externo (meta-models/Muse-Glimmer-1.5-30B-assistant), que requiere la version de oMLX en main (PR jundot/omlx#7172), no comercializada aun.
- Prefill acelerado en M5 mediante INT8 Activation Prefill (`a8_prefill_enabled`), que elevo el procesamiento de 16K tokens de prompt de 930 a 1402 tokens/s.
- No dispone de vision ni audio: el checkpoint no incluye torre multimodal.

## Casos de uso

- Asistencia de codigo en local para desarrolladores en Mac: con 31 tokens/s en greedy (57-60 con drafter) y soporte de tool calling, el modelo puede atender peticiones de codigo de 1200 tokens en servidores oMLX locales sin salir del equipo.
- Agentes integrados con herramientas externas: el ciclo tool-call verificado en oMLX permite construir agentes que invoquen APIs, ejecuten comandos y sinteticen resultados en varios pasos.
- Analisis de documentos largos en Apple Silicon: con 1024K tokens de contexto en Macs de 48 GB o mas, se pueden procesar contratos, expedientes o codebases extensos sin trocear prematuramente.
- Servidor de inferencia personal en red interna: oMLX expone un endpoint HTTP con sampling por defecto (1.0 / 0.95 / top-k 64) adecuado para uso single-batch en un M5 Max.
- Prototipado de pipelines RAG: la ventana de 406K-623K en Macs de 36 GB permite incluir grandes volumentes de contexto recuperado en la misma peticion.
- Generacion de codigo para CI/CD: el modelo puede recibir log de fallo, invocar la herramienta de build y devolver un parche, aunque sin benchmark de calidad formal conviene validar los parches en preproduccion.
- Chat conversacional con razonamiento visible: la separacion de razonamiento y respuesta es util para aplicaciones que necesitan mostrar trazas de decision al usuario final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica expresamente que la prueba realizada en M5 Max (48 GB) es de carga y generacion, no un benchmark de calidad.

Mediciones de rendimiento publicadas:

| Escenario | Configuracion | Resultado |
|---|---|---|
| Decodificacion greedy, peticion de codigo de 1200 tokens | Sin drafter | 31 tokens/s |
| Decodificacion greedy, peticion de codigo de 1200 tokens | Con drafter 4-bit | 57-60 tokens/s |
| Decodificacion con sampling | Sin drafter | 31 tokens/s |
| Decodificacion con sampling | Con drafter 4-bit | 70-76 tokens/s |
| Tasa de aceptacion del drafter | - | 67%-75% |
| Prefill de prompt de 16K tokens | `a8_prefill_enabled` off | 930 tokens/s |
| Prefill de prompt de 16K tokens | `a8_prefill_enabled` on (M5) | 1402 tokens/s |
| Tamano cargado sin drafter | oMLX, M5 Max 48 GB | 15.79 GB |
| Tamano cargado con drafter | oMLX, M5 Max 48 GB | 18.60 GB |

## Requisitos de hardware

- GPU indicadas: solo se han publicado pruebas en Apple Silicon M5 Max con 48 GB y macOS 27.2.1; no hay resultados en NVIDIA ni AMD.
- Compatibilidad por memoria unificada: 24 GB no permite cargar el modelo bajo la guarda de memoria equilibrada de oMLX; 36 GB admite 406K-623K tokens de contexto; 48 GB, 64 GB, 96 GB y 128 GB admiten los 1024K completos.
- Memoria de pesos: 16.7 GB en disco y 15.79 GB cargados en oMLX sin drafter; aproximadamente 18.60 GB si se anade el drafter cuantizado a 4 bits.
- Cache KV: aproximadamente 1.6 GiB por cada 128K tokens en fp16.
- Opciones de despliegue: MLX y oMLX (la libreria declarada es `mlx`); no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y al ser pesos MLX cuantizados con oQ no son directamente utilizables fuera del ecosistema MLX.
- Latencia y throughput medidos: decodificacion de 31 tokens/s sin drafter; 57-76 tokens/s con drafter; prefill de 1402 tokens/s con prefill INT8 en M5.
- Ajuste de memoria: la guarda equilibrada de oMLX reserva entre el 3% y el 8% de la RAM (con tope de 8 GB) y cuenta los pesos a 1.05x el tamano del archivo. Elevar `iogpu.wired_limit_mb` amplia el margen disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| robrrrrt/Muse-Glimmer-1.5-30B-oQ4e | 27.855B logicos (cuantizacion mixta) | 1024K | Apache 2.0 | MLX safetensors | Hugging Face, 0 descargas, 0 likes |
| meta-models/Muse-Glimmer-1.5-30B | ~30B (modelo base) | 1024K | Apache 2.0 | bfloat16 safetensors | Hugging Face, modelo fuente |
| meta-models/Muse-Glimmer-1.5-30B-assistant | No disponible | No disponible | No disponible | No disponible | Hugging Face, drafter separado |

No se identifican en la informacion disponible otros modelos comparables de la misma categoria con datos publicados de parametros, contexto o benchmarks, por lo que la comparativa se limita a las variantes del propio linaje Muse-Glimmer.

## Limitaciones y advertencias

- No existe ninguna evaluacion de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; el unico rendimiento medido es de carga, velocidad y tool calling.
- El checkpoint no incluye torre de vision ni audio, por lo que no puede procesar imagenes ni audio.
- No hay cabeza MTP, lo que descarta esa via de aceleracion.
- La decodificacion especulativa con el drafter requiere una version de oMLX en la rama main (PR #7172) que no esta incluida en 0.8.9 ni 0.8.10.dev1; en versiones publicadas no funciona.
- La cuantizacion es de 4 bits promedio; se espera degradacion de calidad frente al modelo fuente en bfloat16, aunque no se cuantifica en la model card.
- La lista de idiomas no esta disponible; no se puede confirmar cobertura multilingue.
- El modelo solo se ha probado en Apple M5 Max con 48 GB; no hay datos de latencia ni calidad en otras configuraciones hardware.
- La licencia Apache 2.0 se hereda del modelo base; no incluye restricciones comerciales adicionales conocidas, pero conviene verificar la licencia del checkpoint original.
- Los pesos son especificos de MLX; desplegarlos en infraestructura CUDA requeriria reconvertir al formato del runtime correspondiente.
- El alcance del recuento de parametros no esta verificado, por lo que el tamano de 27.855B debe tratarse como orientativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/robrrrrt/Muse-Glimmer-1.5-30B-oQ4e
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter asociado: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Repositorio de oMLX: https://github.com/jundot/omlx
- Pull request del soporte de drafter: https://github.com/jundot/omlx/pull/7172
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
