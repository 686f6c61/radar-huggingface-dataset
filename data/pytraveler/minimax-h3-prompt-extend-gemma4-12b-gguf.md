# pytraveler/MiniMax-H3-Prompt-Extend-Gemma4-12B-GGUF

## Resumen

MiniMax-H3 Prompt Extend Gemma4 12B GGUF es una cuantizacion en formato GGUF del ajuste fino Gemma4-for-MiniMax-H3-Prompt-Extend creado por Wuli-art, publicada por el usuario pytraveler. El modelo transforma una peticion breve del usuario en un prompt estructurado de video y sonido destinado al modelo de generacion audiovisual MiniMax-H3. El prompt generado es texto plano que despues se alimenta, junto con los medios originales, al pipeline de generacion de H3.

El checkpoint unificado cubre dos tareas: FL2VA (texto, primer fotograma, ultimo fotograma o ambos) y Ref2VA (referencias ordenadas de imagen). Se trata de un modelo multimodal de tipo image-text-to-text con 11.907.350.576 parametros en su version completa, orientado a reescritura de prompts y compatible con el ecosistema de llama.cpp.

Su relevancia practica radica en que permite ejecutar localmente, sin conexion a servicios en la nube, la fase de expansion de prompts de un pipeline de generacion de video con audio, con cinco niveles de cuantizacion en el rango de 6,1 a 12,7 GB en disco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje multimodal (image-text-to-text) basado en Gemma 4 12B; la model card no detalla la arquitectura interna |
| Parametros totales | 11.907.350.576 |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible como cifra oficial; los ejemplos y pruebas usan 16.384 tokens de contexto |
| Tipos de cuantizacion | Q3_K_M, Q4_K_M, Q5_K_M, Q6_K y Q8_0 (metodo imatrix), mas proyector multimodal mmproj en F32 |
| Idiomas soportados | Ingles y chino (en, zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria gguf, ejecutable con llama.cpp) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del ajuste fino Wuli-art/Gemma4-for-MiniMax-H3-Prompt-Extend, construido sobre Gemma 4 en su variante unificada de 12B. La model card indica de forma explicita que se trata de la arquitectura unificada de 12B y que el proyector multimodal es mas pequeno de lo habitual en esa arquitectura, por lo que debe emparejarse con este tamano de modelo y no con otros.

Las cuantizaciones se han generado con el metodo imatrix y se distribuyen con un proyector mmproj-F32 compartido por las cinco variantes (0,210 GB). La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. En cuanto a innovaciones, el ajuste fino incorpora instrucciones de sistema diferenciadas para las tareas FL2VA y Ref2VA, extraidas de los workflows de ComfyUI publicados por Wuli-art, y el modelo es capaz de emitir una etiqueta `integrated_multimodal_description:` dentro de su salida estructurada.

## Capacidades

- Generacion de texto en ingles y chino orientada a la reescritura de prompts.
- Expansion de una peticion breve en un prompt estructurado de video y audio con secciones ordenadas, linea de alineacion, primer plano y campos de sonido.
- Soporte multimodal de entrada: acepta imagenes (PNG, JPEG) mediante el proyector mmproj, y texto.
- Tarea FL2VA: admite solo texto (T2VA), solo primer fotograma (I2VA), solo ultimo fotograma (L2VA) o ambos fotogramas.
- Tarea Ref2VA: admite una o varias imagenes de referencia ordenadas por etiqueta.
- Modo de razonamiento activable (etiquetas think mencionadas en la model card), con los que se realizaron las pruebas de control de calidad.
- Parametrizacion de aspect ratio y duracion efectiva en segundos para alinear el prompt con el trabajo de H3.
- Ejecucion local via llama-server con plantilla Jinja.
- No se documentan capacidades de tool calling, uso de agentes, generacion de codigo ni matematicas.

## Casos de uso

- Expansion local de prompts para generacion de video con audio: recibir una frase corta del usuario y devolver un prompt detallado y estructurado listo para el pipeline de MiniMax-H3, evitando enviar prompts a servicios en la nube.
- Interpolacion entre fotogramas (FL2VA): dada una imagen inicial y una final, generado un prompt de transicion de 5,17 segundos y 16:9, orquestar la generacion del video intermedio en H3.
- Animacion de objetos a partir de referencias (Ref2VA): con varias imagenes etiquetadas, producir un prompt que instruya el movimiento o la transformacion de cada objeto referenciado.
- Integracion en ComfyUI: usar el modelo como nodo de reescritura de prompts dentro del flujo de trabajo del rewriter para ComfyUI del propio autor, alimentado por los JSON de sistema de FL2VA y Ref2VA.
- Procesamiento por lotes sin conexion: con `--folder` y los JSON descargados, reescribir cientos de peticiones sin acceso a red, usando tan solo la GPU local.
- Despliegue en entornos con presupuesto de VRAM ajustado: con Q3_K_M (6,087 GB) o Q4_K_M (7,381 GB), ejecutar la reescritura en tarjetas de consumo domesticas.
- Auditoria y reproducibilidad: usar `--raw` para obtener la salida sin postprocesado y validar la estructura exacta de las etiquetas producidas por el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card solo documenta una tabla de pruebas de control de calidad de las cuantizaciones, con resultado "Pass" para las cinco variantes (Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0) en T2VA, Ref2VA y FL2VA.

Desglose de las cuantizaciones (tamano en GB decimales, modelo solo / con proyector):

| Cuantizacion | Modelo solo | Con proyector | Proposito |
|---|---:|---:|---|
| Q3_K_M | 6,087 GB | 6,297 GB | Descarga mas pequena |
| Q4_K_M | 7,381 GB | 7,591 GB | Compacta |
| Q5_K_M | 8,547 GB | 8,757 GB | Punto de partida recomendado |
| Q6_K | 9,786 GB | 9,996 GB | Mayor precision |
| Q8_0 | 12,670 GB | 12,879 GB | Mayor precision del conjunto |

## Requisitos de hardware

- VRAM estimada: entre 6,3 GB (Q3_K_M con proyector) y 12,9 GB (Q8_0 con proyector), mas memoria adicional para el contexto y el procesamiento de medios.
- Configuracion de referencia probada: llama-server con `-c 16384 -np 1 -ngl 99`, es decir, 16.384 tokens de contexto y todos los niveles descargados en GPU, lo que eleva el requisito real de memoria por encima del tamano del archivo.
- GPU recomendadas: cualquier GPU con al menos 16 GB de VRAM para las cuantizaciones bajas y contexto moderado; para Q8_0 y contexto largo se recomienda 24 GB o mas (RTX 3090/4090, A10G, L40S, A100, H100).
- Compatibilidad con GPU de consumo: si, las cuantizaciones Q3_K_M a Q5_K_M son utilizables en GPU de consumo de gama alta.
- Software: llama.cpp build b13627 (con soporte Gemma 4 Unified) o posterior; llama-server con `--mmproj` para entrada de imagen y `--jinja` para la plantilla.
- Otras opciones de despliegue: la model card solo documenta llama.cpp; cualquier otro frontend requiere un loader compatible y la plantilla de tarea correspondiente.
- Latencia y throughput: no disponibles. Las pruebas de calidad usaron temperatura 1,0, top-k 64, top-p 0,95, min-p 0, semilla 42 y limite de 8.192 tokens de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3 Prompt Extend Gemma4 12B GGUF (este) | 11,9 B | 16.384 tokens en pruebas | Reescritura de prompts para H3, multimodal | Apache-2.0 | HF, GGUF |
| MiniMax-H3 Prompt Extend Gemma4 E4B GGUF (mismo autor) | No disponible | No disponible | Reescritura de prompts para H3 | Apache-2.0 | HF, GGUF |
| Gemma4-for-MiniMax-H3-Prompt-Extend (original) | 11,9 B | No disponible | Reescritura de prompts para H3, multimodal | Apache-2.0 | HF, safetensors |
| MiniMax-H3 | No disponible | No disponible | Generacion de video y audio | No disponible | HF |

La comparativa con modelos de proposito general del mismo tamano no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; el ajuste fino esta orientado exclusivamente a prompts audiovisuales, por lo que fuera de ese dominio la calidad es previsiblemente inferior.
- Riesgo de alucinacion: no cuantificado; el modelo genera texto libre que puede contener descripciones incoherentes o etiquetas de seccion incompletas.
- Limitaciones de idioma: solo ingles y chino. No hay soporte declarado de castellano ni de otros idiomas.
- Formato de salida: el ejemplo restaura la etiqueta `integrated_multimodal_description:` solo cuando estan presentes la linea de alineacion, el primer plano y ambos campos de sonido; sin esa validacion, la salida puede quedar sin la etiqueta.
- Compatibilidad: requiere una build de llama.cpp con soporte Gemma 4 Unified; el proyector debe corresponder a este tamano de forma obligatoria.
- Contexto: el limite exacto de contexto no esta declarado; las pruebas se limitaron a 16.384 tokens.
- Uso comercial: la licencia Apache-2.0 permite uso comercial, pero el modelo solo genera prompts; el sistema MiniMax-H3 al que alimenta tiene condiciones propias no cubiertas por esta licencia.
- Reputacion del repositorio: 0 descargas y 0 likes a fecha de la ficha; no existen validaciones externas independientes.
- Privacidad: el ejemplo solo envia prompts e imagenes al servidor local, pero el uso de los workflows JSON remotos de Wuli-art requiere descarga previa si se desea operacion totalmente sin conexion.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/pytraveler/MiniMax-H3-Prompt-Extend-Gemma4-12B-GGUF
- Modelo base (ajuste fino original): https://huggingface.co/Wuli-art/Gemma4-for-MiniMax-H3-Prompt-Extend
- Revision fija de pesos BF16: https://huggingface.co/Wuli-art/Gemma4-for-MiniMax-H3-Prompt-Extend/tree/5b026a984e3483aa8b773c755a49dcb11dab7399
- Variante E4B GGUF: https://huggingface.co/pytraveler/MiniMax-H3-Prompt-Extend-Gemma4-E4B-GGUF
- MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Repositorio ComfyUI del autor: https://github.com/pytraveler/MiniMax-H3-Prompt-Rewriter-ComfyUI
- Build de llama.cpp probada: https://github.com/ggml-org/llama.cpp/tree/7106edaffcf384d6c72a290cb3c2b7e01991b096
- Workflow FL2VA: https://huggingface.co/Wuli-art/Gemma4-for-MiniMax-H3-Prompt-Extend/blob/5b026a984e3483aa8b773c755a49dcb11dab7399/minimax_h3_gemma4_pe_fl2va.json
- Workflow Ref2VA: https://huggingface.co/Wuli-art/Gemma4-for-MiniMax-H3-Prompt-Extend/blob/5b026a984e3483aa8b773c755a49dcb11dab7399/minimax_h3_gemma4_pe_ref2va.json
- Proyector mmproj F32: https://huggingface.co/pytraveler/MiniMax-H3-Prompt-Extend-Gemma4-12B-GGUF/resolve/main/mmproj-MiniMax-H3-Prompt-Extend-Gemma4-12B-F32.gguf
