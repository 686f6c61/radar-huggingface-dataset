# Thox-ai/ThoxScene-4B

## Resumen

ThoxScene-4B es un ajuste fino de ccore/Qwen3.5-4B-3D-Coder (a su vez derivado de Qwen/Qwen3.5-4B) desarrollado por Thox-ai, orientado a la generacion de escenas 3D interactivas en un unico archivo HTML autocontenido mediante Three.js. El modelo recibe una descripcion en lenguaje natural y responde con un bloque de codigo HTML completo que incluye geometria, materiales, iluminacion, animacion y controles de camara en linea, sin dependencias externas mas alla del nucleo de Three.js r160. Con 4.205.751.296 parametros, esta pensado para ejecutarse en dispositivos de la familia ThoxOS (ThoxMini, ThoxClip) y en entornos de escritorio mediante llama.cpp, LM Studio u Ollama.

El modelo se presenta como una linea base documentada (build `v2-lora-r64`), no como una version que haya superado los criterios de promocion predefinidos del programa. En la evaluacion de render sobre un conjunto reservado, obtiene 17 de 24 escenas validas en un solo intento (70,8 %) frente al 20,8 % del modelo base, con un 91,7 % de validez sintactica de JavaScript y solo un 4,2 % de truncamiento en el limite de tokens. El fallo residual conocido es la disciplina de variables en generaciones largas.

La relevancia actual reside en su especializacion: transforma un modelo de codigo generalista en un generador de escenas Three.js con un contrato de servicio claro (pensamiento desactivado, salida directa, un unico bloque HTML) y un corpus de entrenamiento validado mediante render en Chromium headless. La licencia Apache-2.0 facilita su adopcion comercial, aunque el uso previsto se limita a escenas de un solo archivo y no a mundos de escala de videojuego ni a precision de tipo CAD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (qwen3_5), transformer decoder-only |
| Parametros totales | 4.205.751.296 (4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el paquete Ollama usa `num_ctx` 8.192, ampliable por encima para escenas largas |
| Tipos de cuantizacion | GGUF Q4_K_M (2.708.804.384 B), GGUF Q8_0 (4.482.403.104 B), safetensors FP16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen3.5, un transformer decoder-only de 4B parametros, y se obtiene mediante un ajuste fino con LoRA de rango 64 y alpha 128 aplicado sobre todas las capas lineales, con la torre de vision congelada y posterior fusion de los pesos (fp-LoRA r64 / α128, merged). El contrato de servicio exige pensamiento desactivado: con el razonamiento del modelo base activado, el preambulo desplaza la salida directa de escena para la que fue entrenado. La temperatura recomendada es 0,7, top-p 0,95, top-k 20 y penalizacion de repeticion 1,0, con hasta 16K tokens de salida para escenas complejas.

El corpus de entrenamiento (Thox-ai/thoxscene-corpus, privado) contiene 1.348 filas en su version v2: 364 derivadas de ccore/ThreeJS-3D-Scenes (MIT), 960 escenas programaticas de THOX y 24 escenas de showcase de THOX. Cada objetivo paso una validacion de render en Chromium headless (cero errores de consola o pagina, canvas presente, fotograma no vacio) antes de entrar en el corpus. La mediana del objetivo es de 5.069 caracteres, las secuencias se limitaron a 12.288 tokens y no hay solapamiento con las peticiones de la evaluacion reservada. Se realizaron dos intentos acotados: el enviado es `v2-lora-r64`; un segundo intento de ajuste completo (`v2-full-ft1`) obtuvo peores resultados.

## Capacidades

- Generacion de escenas 3D interactivas en un unico archivo HTML autocontenido con Three.js r160 (modulo nucleo fijado, controles de camara implementados en linea, sin addons).
- Generacion de codigo JavaScript y HTML para geometria, materiales, iluminacion y animacion.
- Salida directa sin preambulo de razonamiento cuando el pensamiento esta desactivado (contrato de entrenamiento).
- Generacion de escenas de producto, visualizaciones de datos (MeshStack), dioramas educativos, interiores, mecanismos y escenas voxel.
- Capacidades multilingues limitadas al ingles.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada.
- Capacidades de vision o audio: no disponible (la torre de vision se mantiene congelada durante el ajuste).

## Casos de uso

- Escaparates de producto en dispositivos ThoxOS: el modelo genera una escena Three.js interactiva de un producto a partir de una descripcion en chat, adecuada para ThoxMini y ThoxClip por su tamano de 4B y sus builds GGUF Q4_K_M.
- Prototipado rapido de escenas 3D: un disenador describe un interior o un mecanismo y obtiene en una sola respuesta un archivo HTML ejecutable, lo que reduce el ciclo de iteracion frente a escribir el codigo manualmente.
- Visualizacion de datos en 3D: la generacion de escenas tipo MeshStack permite crear representaciones tridimensionales de conjuntos de datos para presentaciones o paneles internos.
- Dioramas educativos: el modelo produce escenas interactivas con animacion y controles de camara para material didactico, apropiadas por su salida autocontenida y su validacion de render.
- Demos y showcases integrados en aplicaciones: al devolver un unico bloque HTML, la salida puede incrustarse en un WebView aislado de una aplicacion ThoxOS sin dependencias externas.
- Generacion de escenas voxel y de mecanismos simples: el corpus incluye escenas programaticas de este tipo, por lo que el modelo esta ajustado para estas categorias concretas.
- Evaluacion de pipelines de codigo generado: el modelo sirve como linea base reproducible para medir tasas de render valido y validez sintactica en herramientas de generacion de codigo 3D.

## Benchmarks y rendimiento

| Metrica | ThoxScene-4B (`v2-lora-r64`) | Modelo base upstream |
|---|---|---|
| Escenas con render valido en un solo intento | 17/24 (70,8 %) | 5/24 (20,8 %) |
| Validez sintactica de JavaScript | 91,7 % | no disponible |
| Truncamiento en el limite de tokens | 4,2 % | 83,3 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El segundo intento de ajuste completo (`v2-full-ft1`) obtuvo peores resultados que el build enviado, aunque la model card no detalla sus cifras en el fragmento proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,7 GB con GGUF Q4_K_M y unos 4,5 GB con GGUF Q8_0, segun los tamanos de archivo publicados; el FP16 en safetensors requiere del orden de 8,4 GB solo para los pesos, mas overhead de contexto.
- GPU recomendadas: no especificadas en la model card; por tamano, cabe en GPU de consumo con al menos 8 GB de VRAM en Q4_K_M y 12 GB en Q8_0.
- Cabe en GPU de consumo: si, en tarjetas tipo RTX 3060/4060 o superiores con la cuantizacion adecuada; el modelo esta disenado tambien para ejecucion en dispositivo (ThoxMini, ThoxClip).
- Opciones de despliegue: llama.cpp (build reciente con soporte de Qwen3.5), LM Studio (desactivar MTP para esta familia), Ollama (`ollama run Thox-ai/thoxscene-4b` para Q4_K_M y `:q8_0` para Q8_0), y safetensors FP16 en el repositorio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Nota de contexto: el paquete de Ollama usa `num_ctx` 8.192; para las escenas mas largas debe aumentarse por encima de ese valor y permitir hasta 16K tokens de salida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en escenas 3D | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxScene-4B | 4B | no disponible (paquete con 8.192) | 70,8 % de render valido en un intento | Apache-2.0 | Hugging Face, Ollama |
| ccore/Qwen3.5-4B-3D-Coder | 4B | no disponible | 20,8 % de render valido en un intento (modelo base upstream) | no disponible | Hugging Face |
| Qwen/Qwen3.5-4B | 4B | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita a los modelos de la cadena de derivacion citados en la model card; no se dispone de datos de otros generadores de escenas Three.js comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no alcanzo los criterios de promocion predefinidos del programa; debe tratarse como una linea base con un fallo residual conocido: la disciplina de variables en generaciones largas.
- El HTML y JavaScript generados son codigo no confiable: deben ejecutarse solo en un WebView en sandbox o en un frame aislado sin acceso a APIs privilegiadas, archivos locales ni credenciales, nunca en un contexto de pagina de confianza.
- El truncamiento en el limite de tokens, aunque bajo (4,2 %), puede producir archivos incompletos en escenas muy complejas.
- El soporte de idiomas se limita al ingles; no se declaran capacidades multilingues.
- El uso previsto excluye mundos de escala de videojuego, precision de tipo CAD y generacion de codigo para contextos de ejecucion privilegiados.
- Con el pensamiento activado, el preambulo de razonamiento del modelo base desplaza la salida directa de escena; es imprescindible desactivarlo en llama.cpp, LM Studio (`"think": false` en la API de Ollama) y desactivar MTP en LM Studio para esta familia.
- El corpus de entrenamiento es privado y no se detalla la composicion completa de sesgos; no se han publicado evaluaciones de sesgo en la informacion disponible.
- La model card no especifica la longitud de contexto nativa del modelo base, lo que limita la planificacion de despliegues con ventanas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxScene-4B
- Modelo base intermedio: https://huggingface.co/ccore/Qwen3.5-4B-3D-Coder
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-4B
- Corpus de escenas Three.js de referencia: ccore/ThreeJS-3D-Scenes (MIT), referenciado en la model card
- Organizacion Thox-ai en Hugging Face: https://huggingface.co/Thox-ai
- Imagen de familia de dispositivos: https://huggingface.co/Thox-ai/ThoxEdge-RustCoder-0.5B/resolve/main/hero-family.png
