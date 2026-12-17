# Ziyaad30/sulphur-2-distilled-gguf

## Resumen

Sulphur 2 Distilled GGUF es un repositorio que reúne, en un único paquete, los componentes cuantizados necesarios para ejecutar el modelo de generación de vídeo LTX-2.3 Distilled con el LoRA experimental Sulphur. Lo publica el usuario Ziyaad30 y no es una versión oficial de Lightricks ni de SulphurAI, sino una colección ensamblada a partir de repositorios de terceros (QuantStack, Unsloth y woctordho) para facilitar la descarga y la puesta en marcha.

El componente principal es un diffusion transformer LTX-2.3 en formato GGUF Q4_K_M, acompañado de un codificador de texto Gemma 3 12B instruction-tuned en Q3_K_M, conectores de embeddings, VAEs de vídeo y audio, y un adaptador LoRA opcional. El pipeline declarado es text-to-video, con soporte también para image-to-video y generación de audio-vídeo conjunto.

Su relevancia actual reside en que permite desplegar un modelo de vídeo con audio en hardware de consumo mediante cuantización GGUF, algo poco habitual en esta categoría, aunque el repositorio ocupa 50,6 GB y el autor no publica requisitos de memoria verificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (LTX-2.3) con VAE de vídeo y audio, más codificador de texto Gemma 3 12B |
| Parametros totales | No disponible (el autor no verifica el recuento; los nombres de fichero sugieren 22B para el transformer, dato no confirmado) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (transformer) y Q3_K_M (text encoder); resto de componentes en safetensors sin cuantizar |
| Idiomas soportados | No disponible |
| Licencia | ltx-2-community-license-agreement |
| Formato de pesos | GGUF (transformer y text encoder), safetensors (conectores, VAEs y LoRA) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo único, sino seis componentes que deben cargarse de forma coordinada: el diffusion transformer LTX-2.3 distilled cuantizado a Q4_K_M, el codificador de texto Gemma 3 12B instruction-tuned en Q3_K_M, los conectores de embeddings que enlazan la condición de texto con el transformer, los VAEs de vídeo y audio que decodifican los latentes generados, y un adaptador LoRA experimental de rango 1024 con factor de fuerza 0,9.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF, DPO o destilación específicas más allá de la denominación "distilled" del modelo base. Tampoco se documentan innovaciones técnicas del pipeline de difusión ni detalles del mecanismo de atención. El LoRA es opcional, se carga por separado del GGUF base y su intensidad puede ajustarse en tiempo de ejecución.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video), el pipeline declarado en el repositorio.
- Generación de vídeo a partir de imagen (image-to-video), según la model card.
- Generación conjunta de vídeo y audio, gracias al VAE de audio incluido.
- Aplicación opcional de un adaptador LoRA experimental (Sulphur) durante la inferencia del transformer.
- Carga del transformer y del codificador de texto en formato GGUF, compatible con runtimes que soporten cuantización GGUF para difusión.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo.

## Casos de uso

- Generación de clips de vídeo para prototipado creativo: el modelo puede producir vídeos cortos a partir de prompts de texto en un entorno local, útil para equipos que quieren explorar ideas sin depender de servicios en la nube.
- Vídeo con audio sincronizado: al incluir un VAE de audio, permite generar clips con pista sonora asociada, adecuado para demos, animáticas o contenido para redes sociales.
- Animación de imágenes fijas: el soporte image-to-video permite dar movimiento a ilustraciones o fotografías, un caso habitual en marketing y previsualización de producto.
- Experimentación con adaptadores LoRA: investigadores pueden aplicar el LoRA Sulphur con distinta intensidad para estudiar el efecto de la adaptación sobre el estilo o la calidad del vídeo generado.
- Evaluación de cuantización en modelos de difusión: el repositorio sirve para comparar el impacto de Q4_K_M en el transformer y Q3_K_M en el codificador de texto frente a los pesos originales en safetensors.
- Integración en pipelines de creación de contenido: al estar todos los componentes en un mismo repositorio, facilita la automatización de descargas y el despliegue en entornos con runtimes compatibles con GGUF.
- Investigación académica sobre generación de vídeo: permite reproducir experimentos con LTX-2.3 en hardware más modesto que el requerido por los pesos sin cuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 50,6 GB, por lo que el almacenamiento disponible debe superar esa cifra con margen para el runtime y los ficheros temporales.
- El autor indica explícitamente que los requisitos de memoria y las resoluciones alcanzables dependen del runtime, la implementación de cuantización, la estrategia de offloading y el hardware; no se publican cifras de VRAM.
- No se especifican GPU recomendadas ni si el modelo cabe en tarjetas de consumo; el uso de GGUF Q4_K_M y Q3_K_M sugiere que el objetivo es reducir la huella frente a los pesos completos, pero no hay datos confirmados.
- No se documentan opciones de despliegue concretas (vLLM, llama.cpp, Ollama, TGI u otras); la model card solo indica que se requiere un runtime compatible con carga de GGUF para difusión, conectores LTX-2.3, VAEs y aplicación opcional de LoRA.
- No hay datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sulphur 2 Distilled GGUF | No disponible | No disponible | Sin benchmarks publicados | ltx-2-community-license-agreement | Hugging Face, 1069 descargas |
| LTX-2.3-GGUF (QuantStack) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| LTX-2.3-GGUF (Unsloth) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Sulphur-2-base (SulphurAI) | No disponible | No disponible | No disponible | No disponible | Hugging Face |

La comparativa se limita a los repositorios de origen citados en la model card, ya que no se dispone de datos de rendimiento ni de especificaciones verificadas para ninguno de ellos.

## Limitaciones y advertencias

- El repositorio es una colección ensamblada de forma independiente y no es una versión oficial de Lightricks, SulphurAI, Unsloth ni QuantStack.
- Los componentes provienen de repositorios distintos y pueden estar sujetos a licencias y requisitos de redistribución diferentes; la model card recomienda consultar los repositorios originales antes de usar, redistribuir o desplegar comercialmente.
- La licencia declarada es ltx-2-community-license-agreement, cuyos términos concretos no se detallan en la información disponible; conviene revisarla antes de cualquier uso comercial.
- El LoRA Sulphur es experimental y opcional; su calidad y estabilidad no están documentadas.
- No se publican requisitos de memoria, resoluciones alcanzables ni rendimiento, por lo que el despliegue en producción requiere validación propia.
- No hay información sobre sesgos, riesgo de alucinación, idiomas soportados ni limitaciones de contexto.
- El recuento de parámetros no está verificado por el autor y no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Ziyaad30/sulphur-2-distilled-gguf
- Modelo base: https://huggingface.co/SulphurAI/Sulphur-2-base
- Diffusion transformer (QuantStack): https://huggingface.co/QuantStack/LTX-2.3-GGUF
- Codificador de texto Gemma 3 (Unsloth): https://huggingface.co/unsloth/gemma-3-12b-it-GGUF
- Componentes LTX-2.3 (Unsloth): https://huggingface.co/unsloth/LTX-2.3-GGUF
- LoRA Sulphur (woctordho): https://huggingface.co/woctordho/ltx-lora-pruned
- Organización Lightricks: https://huggingface.co/Lightricks
- Organización SulphurAI: https://huggingface.co/SulphurAI
