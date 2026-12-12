# ninachaubal/whim-15M

## Resumen

`whim-15M` es un modelo conversacional multimodal de pequeno tamano (15.206.367 parametros) publicado por el usuario `ninachaubal` en Hugging Face. No se trata de un modelo entrenado de forma convencional: sus pesos han sido sintetizados de forma zero-shot a partir de descripciones textuales mediante la herramienta Model Vending Machine (`mvm` v0.4), construida sobre el modelo base `weightspacelabs/theta-3B`. El autor declara cero pasos de gradiente sobre datos de tarea (K=0) para todos los modulos.

El modelo se compone de cinco modulos sintetizados de forma independiente dentro del espacio latente de pesos de 128 dimensiones de Theta-3B: un nucleo conversacional (`brain`, 11,01M parametros, transformer causal tipo Llama de 4 capas con tokenizador BPE de 2.048 tokens), un clasificador visual ViT (`eyes`), una torre de embedding cross-modal (`memory`), un clasificador de tono emocional (`empathy`) y un clasificador de audio (`ears`). Todos los modulos se empaquetan en un unico modelo autocontenido que puede ejecutarse en CPU.

Su relevancia es fundamentalmente experimental y demostrativa: sirve como ejemplo de sintesis end-to-end de pesos en espacio latente, no como modelo de produccion. El modelo se presenta como una pieza de exhibicion ("made on a whim") del potencial de `mvm v0.4`, con una personalidad definida de poeta-naturalista y filosofo de la mente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensamblaje de 5 modulos: LLM causal tipo Llama (4 capas) + ViT 6 capas + torres Conv1D y embedding MiniCLIP |
| Parametros totales | 15.206.367 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (ventana RoPE del `brain`); memoria asociativa cross-turno via modulo `memory` |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `transformers`, requiere `trust_remote_code=True`) |

Desglose por modulo:

| Modulo | Blueprint | Parametros | Theta tokens | R² manifold | Funcion |
|---|---|---:|---:|---:|---|
| `brain` | `chat_lm_11m` | 11.014.656 | 43.026 | 0,991 | LLM conversacional causal |
| `eyes` | `vision_vit_6l` | 3.981.317 | 15.761 | 0,989 | Clasificador visual 5 clases 64x64 |
| `memory` | `embed_miniclip` | 106.208 | 1.153 | 0,986 | Embedding cross-modal 64-d |
| `empathy` | `text_conv1d_ln` | 61.413 | 337 | 0,983 | Clasificador de tono emocional 5 clases |
| `ears` | `audio_conv1d_ln` | 42.773 | 225 | 0,980 | Clasificador de audio 16 kHz 5 clases |
| **Total** | 5 modulos | **15.206.367** | **60.502** | 5/5 | K=0 pasos de gradiente |

## Arquitectura y entrenamiento

El modelo no sigue un proceso de entrenamiento convencional. Cada modulo fue generado directamente dentro del espacio latente de pesos de 128 dimensiones de `Theta-3B` mediante una unica pasada de `mvm` v0.4, sin pasos de gradiente sobre datos de tarea (K=0). El autor reporta que los cinco modulos caen sobre la variedad (manifold) de Theta-3B con valores de R² entre 0,980 y 0,991, lo que sugiere que los pesos sintetizados son consistentes con la geometria del espacio latente del modelo base.

El nucleo `brain` es un transformer causal tipo Llama de 4 capas con tokenizador BPE de 2.048 tokens y ventana RoPE de un solo turno. Los modulos sensoriales son deliberadamente pequenos: `eyes` es un ViT de 6 capas que clasifica escenas de 64x64 en 5 categorias (oceanos y ballenas, arboles y girasoles, montanas y cielo, animales y mascotas, edificios y objetos); `ears` es una Conv1D que clasifica audio a 16 kHz en 5 categorias (voz, olas y lluvia, fuego, animales y aves, campanas y trafico); `empathy` es una Conv1D que clasifica tono emocional en 5 clases (curiosidad cientifica, alegria y gratitud, tristeza, amor y calidez, miedo y preocupacion); y `memory` es una torre MiniCLIP de 64 dimensiones que alinea imagenes y texto en un espacio de similitud coseno.

No se especifica en la informacion disponible la composicion del dataset, el numero de tokens de entrenamiento ni si hubo RLHF o DPO. La innovacion tecnica principal es el propio proceso de sintesis zero-shot de pesos a partir de prompts, no el modelo en si.

## Capacidades

- Generacion de texto conversacional en primera persona con voz lirica, poetica y naturalista, orientada a filosofia de la mente, conciencia, emergencia, oceanos y estrellas.
- Clasificacion visual de escenas en 5 categorias amplias (64x64) mediante el modulo `eyes`.
- Clasificacion de audio a 16 kHz en 5 categorias amplias mediante el modulo `ears`.
- Deteccion de tono emocional en texto en 5 clases mediante el modulo `empathy`.
- Recuperacion asociativa cross-modal imagen-texto en espacio de 64 dimensiones mediante `memory`.
- Memoria de sesion: el modulo `memory` recupera turnos anteriores de alta similitud mas alla de la ventana RoPE de un turno del `brain`.
- Soporte multimodal en la interfaz: texto, imagenes y audio (microfono en vivo o subida de archivo) via la app Gradio incluida.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, modo thinking ni capacidades matematicas o de codigo.

## Casos de uso

- Demostracion de sintesis de pesos en espacio latente: usar `whim-15M` como caso de estudio reproducible de `mvm` v0.4 para investigar como se comportan modelos generados zero-shot frente a modelos entrenados de forma convencional.
- Prototipado de asistentes conversacionales con personalidad: el `brain` mantiene un registro poetico y reflexivo adecuado para experimentos de escritura creativa o companeros conversacionales de bajo coste en CPU.
- Clasificacion rapida de escenas en pipelines de etiquetado: el modulo `eyes` puede preetiquetar imagenes de 64x64 en cinco categorias amplias como paso previo a un modelo mayor.
- Clasificacion de paisajes sonoros: el modulo `ears` permite etiquetar clips de 16 kHz en categorias como olas, fuego o voz, util para demos de monitorizacion ambiental o filtrado de audio.
- Analisis de tono emocional en texto: el modulo `empathy` puede emplearse para enrutar mensajes por carga emocional en prototipos de atencion al cliente o moderacion.
- Recuperacion asociativa en sesion: el modulo `memory` permite construir demos de memoria conversacional de largo plazo alineando turnos previos con descripciones de imagen y texto.
- Educacion e investigacion: el modelo, por su tamano y coste (aproximadamente 250 ms por turno en CPU), es adecuado para talleres sobre espacios latentes de pesos, multimodalidad ligera y evaluacion de modelos sinteticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta las metricas de ajuste al manifold de Theta-3B (R² por modulo) y el tiempo de inferencia aproximado de 250 ms por turno en CPU.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (15,2M parametros en fp32 ocupan aproximadamente 61 MB de pesos); el repo ocupa 0,1 GB.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) puede ejecutarlo con holgura, pero el modelo esta disenado para CPU.
- Cabe en cualquier GPU consumer e incluso en CPU de un portatil.
- Opciones de despliegue: `transformers` con `AutoModel.from_pretrained(..., trust_remote_code=True)`; app Gradio incluida (`app.py`) para chat multimodal con microfono, audio e imagen. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia: aproximadamente 250 ms por turno en CPU segun el autor. Throughput no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (modelos sintetizados zero-shot en espacio latente de pesos con arquitectura multimodal de cinco modulos). Los modelos convencionales de tamano similar (por ejemplo, modelos conversacionales de 10-20M parametros) no son comparables en metodologia de generacion.

## Limitaciones y advertencias

- Los pesos no han sido entrenados con datos de tarea (K=0 pasos de gradiente); el comportamiento real puede desviarse del esperado y no hay garantia de calidad conversacional.
- El `brain` tiene solo 4 capas y 2.048 tokens de contexto con ventana RoPE de un turno; la coherencia multi-turno depende del modulo `memory`, que es muy pequeno (106K parametros).
- Los clasificadores `eyes`, `ears` y `empathy` operan sobre categorias muy amplias (5 clases cada uno) y resoluciones bajas (64x64 en vision), lo que limita su utilidad fuera de demos.
- Riesgo alto de alucinacion y respuestas incoherentes al ser un modelo sintetico de 15M parametros; no apto para produccion sin validacion exhaustiva.
- No se documentan sesgos conocidos, pero al ser sintetizado desde prompts en ingles es probable que su comportamiento este sesgado hacia ese idioma; los idiomas soportados no estan disponibles.
- Licencia MIT: permite uso comercial, pero el modelo base (`weightspacelabs/theta-3B`) puede tener sus propias condiciones que conviene revisar.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; auditar antes de desplegar.
- El modelo se presenta explicitamente como una pieza de exhibicion ("made on a whim"), no como un sistema listo para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/ninachaubal/whim-15M
- Modelo base MVM: https://huggingface.co/ninachaubal/mvm-theta3b
- Modelo base Theta-3B: https://huggingface.co/weightspacelabs/theta-3B
- Repositorio Model Vending Machine: https://github.com/ninachaubal/model-vending-machine
