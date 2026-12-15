# Valerois/Refraction-Stellar-27B-GGUF-Preview

## Resumen

Refraction-Stellar-27B-GGUF-Preview es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.8-27B desarrollado por Valerois, especializado en generación de código para diseño web, escenas 3D interactivas y animaciones. La versión v1.2 se centra en prompts breves donde el modelo toma las decisiones visuales, y se distribuye en formato GGUF cuantizado en precisión mixta (11,59 GiB para el archivo principal IQ3_XXS) para su ejecución local con llama.cpp y LM Studio.

El modelo incorpora una cabeza de predicción multi-token (MTP) para decodificación especulativa y un proyector de visión opcional (885 MiB) para leer imágenes y capturas de pantalla. Declara una ventana de contexto de 262.144 tokens, aunque el autor advierte que el contexto real disponible depende de la GPU, el runtime y la precisión de caché. Se publica bajo licencia Apache 2.0 y soporta inglés y turco.

Su relevancia radica en que ofrece, en un tamaño de 27.000 millones de parámetros y con requisitos de hardware moderados gracias a la cuantización IQ3_XXS, capacidades de generación de frontend, Three.js, Blender (bpy) y Canvas que normalmente requieren modelos mucho más grandes o servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de Qwen/Qwen3.8-27B) con cabeza MTP (multi-token prediction) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens declarados (verificado de forma parcial; el autor no confirma 128K en GPU de 16 GB) |
| Tipos de cuantizacion | IQ3_XXS, IQ3_S, Q4_K, Q5_K, Q8_0, F32 (precisión mixta; 770 tensores) |
| Idiomas soportados | en, tr |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector de visión en GGUF F16 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B como base y se afina sobre un conjunto de datos mixto orientado a código y diseño visual. La arquitectura subyacente es un transformer con una cabeza de predicción multi-token (MTP) integrada en el archivo GGUF principal, lo que habilita decodificación especulativa cuando el runtime lo soporta. El archivo IQ3_XXS contiene 770 tensores distribuidos en 128 IQ3_XXS, 105 IQ3_S, 81 Q4_K, 48 Q5_K, 48 Q8_0 y 360 F32.

El entrenamiento de la versión v1.2 procesó 102.585.055 tokens, con selección del paso 1.980 mediante validación (el texto de la model card queda truncado en ese punto). Los datasets declarados incluyen CCORE-Web-Designs, UIGEN-T2, UIGEN-T3-Dataset-Extended-Reasoning, halo-blender-bpy-sft, Alpha-WebDesign-Pro-60h, nvidia/OpenCodeReasoning, OpenThoughts3-1.2M, turkish-reasoning-distilled-sft, claude-opus-4.6-4.7-reasoning-8.7k, opus-4.6-frontend-development, ThreeJS-3D-Scenes-v2, Fable-Kawaii-3D-ThreeJS y qwen3.8-max-glm5.2-kimi-k3-distillation. No se detalla si hubo RLHF o DPO.

## Capacidades

- Generación de código para sitios web, páginas de producto y interfaces HTML/CSS.
- Generación de escenas 3D interactivas con Three.js y animaciones sobre Canvas.
- Scripting para Blender mediante bpy.
- Razonamiento extendido opcional (modo thinking, desactivable con `--reasoning off`).
- Decodificación especulativa mediante la cabeza MTP integrada.
- Entrada de imágenes y capturas de pantalla mediante el proyector de visión opcional (mmproj F16).
- Soporte multilingüe limitado a inglés y turco.
- Compatibilidad con endpoints y plantilla de chat conversacional.
- No se menciona soporte explícito de tool calling o function calling en la información disponible.

## Casos de uso

- **Prototipado rápido de sitios web**: a partir de un brief corto en inglés (por ejemplo, "Design a ceramics studio website"), el modelo genera HTML completo con layout y composición, adecuado para validar ideas de diseño antes de pasar a producción.
- **Generación de páginas de producto**: el modelo produce páginas de comercio electrónico (por ejemplo, una página de café) con maquetación y estilos, aprovechando su entrenamiento en datasets de diseño web como Alpha-WebDesign-Pro-60h y CCORE-Web-Designs.
- **Escenas 3D interactivas con Three.js**: puede crear escenas como un planetario o un museo espacial, gracias a su ajuste sobre ThreeJS-3D-Scenes-v2 y Fable-Kawaii-3D-ThreeJS.
- **Animaciones 2D sobre Canvas**: genera animaciones como una noche lluviosa con skyline, útil para prototipos de visualizaciones y demos interactivas.
- **Automatización de Blender**: mediante scripting bpy (entrenado con halo-blender-bpy-sft), el modelo puede generar scripts para construir o animar escenas 3D en Blender.
- **Análisis de capturas de pantalla**: con el proyector de visión opcional, el modelo puede leer imágenes y capturas para iterar sobre diseños existentes o describir interfaces.
- **Ejecución local en estaciones de trabajo**: al distribuirse en GGUF IQ3_XXS de 11,59 GiB, permite generar código y diseños en equipos con GPU de consumo, sin depender de APIs externas.

## Benchmarks y rendimiento

| Evaluación | Resultado | Condiciones |
|---|---:|---|
| HumanEval | 132 / 164 | Plantilla de chat nativa, decodificación greedy, 1.280 tokens de salida incluyendo thinking |
| HumanEval | 148 / 164 | Completado crudo con bloque think cerrado, KV Q4_0, mismo presupuesto de salida |
| VCBench v1 | 57,2 / 100 | 48 tareas, puntuación automática, sin juez visual, 20 pasos, 16.384 tokens por turno |
| Prompts visuales cortos | 19 / 20 renderizados | Thinking off, 15.360 tokens de salida, sin prompt Studio |

El desglose de VCBench v1 fue 37,5 en diseño, 25,0 en Blender y 87,5 en vídeo; cinco tareas tuvieron errores de API y se mantuvieron en la puntuación. En la primera ejecución de HumanEval, 28 respuestas fallidas alcanzaron el presupuesto de tokens. El autor advierte que son mediciones internas y que puede haber solapamiento con el entrenamiento. Una ejecución exploratoria separada se excluyó de la tabla por cambiar ajustes a mitad de la evaluación.

## Requisitos de hardware

- **VRAM estimada para inferencia**: el archivo principal IQ3_XXS ocupa 11,59 GiB; con caché KV en Q4_0 y contexto de 32K, el consumo total se sitúa en torno a 14-16 GB de VRAM. El proyector de visión añade 885 MiB.
- **GPU recomendadas**: RTX 4090 (24 GB) o superior para contexto extendido; A100/H100 para despliegues con contexto muy largo. El autor no confirma 128K de contexto en GPU de 16 GB.
- **GPU de consumo**: cabe en GPUs de 16 GB o más con cuantización IQ3_XXS y caché Q4_0; en 12 GB sería ajustado con contexto reducido.
- **Opciones de despliegue**: llama.cpp (llama-server), LM Studio, y cualquier runtime compatible con GGUF. El comando de referencia es `llama-server -m Stellar-27B-v1.2-IQ3_XXS.gguf -ngl 99 -fa on -ctk q4_0 -ctv q4_0 -c 32768 -np 1 --reasoning off`.
- **Latencia y throughput**: no disponibles; el autor indica que la aceleración depende del soporte y configuración del runtime.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Refraction-Stellar-27B (este) | 27,3B | 262.144 (declarado) | Apache 2.0 | GGUF | Especializado en diseño web, Three.js, Blender |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | no disponible | no disponible | Modelo base generalista del que deriva |
| Stellar 1.5 (Valerois/Stellar-27-B) | no disponible | no disponible | no disponible | no disponible | Versión más reciente del mismo autor, recomendada en la model card |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo puede identificarse como Qwen en conversación, ya que es un fine-tune de Qwen3.8-27B.
- Algunos prompts pueden producir generaciones muy largas o llamadas repetidas a herramientas; se recomienda una política de parada a nivel de aplicación para trabajo desatendido.
- Los benchmarks son mediciones internas con posible solapamiento con datos de entrenamiento.
- En la ejecución exploratoria excluida, algunas salidas dependían de recursos no disponibles y algunas escenas 3D tenían encuadre o iluminación deficientes.
- El contexto real disponible depende de GPU, runtime, precisión de caché y proyector; no se ha verificado 128K en GPU de 16 GB.
- Soporte de idiomas limitado a inglés y turco.
- Es una versión preview (v1.2); el autor recomienda Stellar 1.5 para la versión actual.
- No se menciona soporte de tool calling ni function calling; el comportamiento de agentes no está documentado.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los datasets de entrenamiento declarados.

## Enlaces

- Hugging Face: https://huggingface.co/Valerois/Refraction-Stellar-27B-GGUF-Preview
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Versión actual recomendada: https://huggingface.co/Valerois/Stellar-27-B
- Perfil del autor: https://huggingface.co/Valerois
- Dataset VCBench v1: https://huggingface.co/datasets/Valerois/vcbench/tree/1a07ed8756051876ccb7629a50665a1578fec818
- Descarga IQ3_XXS: https://huggingface.co/Valerois/Refraction-Stellar-27B-GGUF-Preview/resolve/main/Stellar-27B-v1.2-IQ3_XXS.gguf?download=true
- Proyector de visión: https://huggingface.co/Valerois/Refraction-Stellar-27B-GGUF-Preview/resolve/main/mmproj-Stellar-27B-F16.gguf?download=true
