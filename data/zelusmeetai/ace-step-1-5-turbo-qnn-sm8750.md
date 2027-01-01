# zelusmeetai/ACE-Step-1.5-Turbo-QNN-SM8750

## Resumen

ACE-Step-1.5-Turbo-QNN-SM8750 es un paquete de context binaries de Qualcomm QNN HTP correspondientes al decodificador VAE del modelo de generacion musical ACE-Step 1.5 Turbo, compilados especificamente para el SoC Snapdragon SM8750 (Snapdragon 8 Elite) con QAIRT 2.52 en precision FP16. No es un modelo nuevo ni un fine-tuning: el autor (zelusmeetai) ha convertido los pesos GGUF publicados por Serveurperso en un formato ejecutable por el Hexagon Tensor Processor (HTP) de Qualcomm, sin reentrenamiento, para habilitar generacion musical en el dispositivo dentro de la aplicacion Tui AI.

El interes de esta publicacion es que ejemplifica la cadena de despliegue edge de modelos generativos de audio: partir de pesos abiertos (MIT), cuantizarlos/conceptualizarlos a GGUF y finalmente compilarlos a binarios QNN para un SoC movil concreto. El repositorio ocupa aproximadamente 0,4 GB, lo que encaja con un decodificador VAE en FP16 y no con el modelo completo (el difusor generador de audio no esta incluido en este repo).

La ficha es relevante para desarrolladores que quieran integrar generacion de musica en Android/Windows on Snapdragon sin depender de nube, o para quienes necesiten evaluar el estado del soporte QNN del ecosistema musical open source. La licencia MIT del modelo original se mantiene en esta redistribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el paquete contiene context binaries QNN HTP del decodificador VAE de ACE-Step 1.5; el modelo base es de difusion generativa de audio, detalles no disponibles) |
| Parametros totales | no disponible (solo se indica el tamano del repo, 0,4 GB, y que corresponde al decodificador VAE) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (QNN HTP, QAIRT 2.52); los pesos fuente estan en GGUF (tipo de cuantizacion del GGUF no disponible) |
| Idiomas soportados | no disponible (modelo de generacion musical, no de texto) |
| Licencia | MIT |
| Formato de pesos | QNN context binaries (.bin/.serialized) para HTP de Qualcomm; pesos fuente GGUF |

## Arquitectura y entrenamiento

No hay informacion publicada sobre el entrenamiento del modelo original ACE-Step 1.5 Turbo (datos, numero de tokens, composicion del dataset, RLHF/DPO, etc.). Lo que si se describe en la model card es el proceso de conversion: los pesos GGUF de Serveurperso (ACE-Step-1.5-GGUF) se han compilado con Qualcomm AI Runtime (QAIRT) version 2.52 generando context binaries ejecutables en el HTP del Snapdragon SM8750 en FP16. No hubo reentrenamiento ni ajuste fino.

Tecnicamente, el paquete cubre la etapa del decodificador VAE, es decir, la conversacion de latentes a audio waveform (o su inversa, segun el grafo compilado; no se especifica). Para una inferencia completa de generacion musical con ACE-Step 1.5 haria falta tambien el difusor (texto/condicionamiento a latentes), que no aparece en este repositorio. El uso de context binaries QNN permite ejecutar el grafo en la NPU/Hexagon sin necesidad de runtime de PyTorch en el dispositivo, con las restricciones tipicas de QNN (operadores soportados, formas estaticas, precision fija).

## Capacidades

- Generacion musical (el modelo base ACE-Step 1.5 es un generador de audio/musica por difusion; esta publicacion solo aporta el decodificador VAE compilado).
- Ejecucion acelerada en el HTP de Qualcomm Snapdragon SM8750 mediante QNN, lo que reduce consumo y latencia frente a CPU.
- Funcionamiento offline en dispositivo: no requiere conexion a red ni inferencia en servidor.
- Integracion en aplicaciones moviles/PC con Snapdragon (Windows on Snapdragon, Android) a traves del SDK de QNN.
- No se indican capacidades de texto, codigo, vision, tool calling, agentes, razonamiento multi-paso ni multilingue en la informacion disponible.
- No se describen modos especiales (thinking, audio, vision) ni tecnicas como decodificacion especulativa.

## Casos de uso

- Generacion musical en Android en dispositivos con Snapdragon 8 Elite (SM8750): integrar los context binaries en una app como Tui AI para sintetizar o reconstruir audio a partir de los latentes del difusor, sin enviar datos a la nube.
- Prosodia o BGM personalizada en apps de edicion de video movil: usar el VAE para decodificar latentes generados por el difusor y obtener waveforms con baja latencia dentro del telefono.
- Prototipado de pipelines on-device para investigacion: servirse de este repo como referencia de como pasar un modelo GGUF de audio a QNN HTP, midiendo rendimiento real en Hexagon.
- Demos de IA generativa local en ferias o escenarios sin conectividad: la ejecucion en HTP permite demostrar generacion musical sin red ni GPU.
- Implementacion de apps de musica para Windows on Snapdragon: reutilizar los binarios (o recompilar con QAIRT) en equipos con el mismo SoC, por ejemplo crear pistas de fondo en tiempo real.
- Benchmark interno de despliegue edge: comparar el decodificador VAE en HTP frente a CPU/GPU en el mismo dispositivo para decidir que etapa repartir a la NPU.
- Base para un SDK de generacion de audio para desarrolladores hispanohablantes: al ser MIT, es material legalmente reutilizable como ejemplo de empaquetado QNN.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- SoC: Qualcomm Snapdragon SM8750 (Snapdragon 8 Elite) y HTP compatible; los context binaries estan compilados para esa plataforma y QAIRT 2.52, por lo que no son portables a otros chips sin recompilacion.
- VRAM/RAM: no disponible. El repo ocupa 0,4 GB, lo que da una cota del espacio en almacenamiento y, en memoria del dispositivo, del orden de ese tamano cargado en el HTP/CPU (dato exacto no disponible).
- GPU/dispositivos recomendados: dispositivo con Snapdragon 8 Elite (telefonos Android de gama alta, algunos portatiles con Snapdragon X Elite o superior no estan cubiertos por esta compilacion concreta). No aplica a NVIDIA A100, H100 ni RTX 4090 en su forma actual (binarios QNN propietarios).
- Cabe en hardware consumer con SoC Snapdragon compatible; no cabe en GPUs consumer de NVIDIA/AMD sin reconversion.
- Opciones de despliegue: runtime de Qualcomm (QNN / QAIRT 2.52) con backends HTP; no soporta directamente vLLM, llama.cpp, Ollama ni TGI (son para LLM y no conocen el formato QNN).
- Latencia y throughput: no disponibles. Dependeran del dispositivo y del grafo exacto del decodificador.

## Comparativa con modelos similares

| Modelo | Formato | Destino | Licencia | Notas |
|---|---|---|---|---|
| ACE-Step-1.5-Turbo-QNN-SM8750 (este) | QNN context binaries FP16 | Snapdragon SM8750 (HTP) | MIT | Solo decodificador VAE; 0,4 GB |
| ACE-Step 1.5 Turbo (original) | pesos del modelo base (formato no disponible) | GPU/CPU general | no disponible en la info | Funcionalidad completa, no edge |
| ACE-Step-1.5-GGUF (Serveurperso) | GGUF | CPU/GPU con llama.cpp u otros | no disponible en la info | Pesos fuente de esta conversion |
| ACE-Step 1.5 Turbo en QNN para otros SoC | QNN | otros Snapdragon | no disponible | No publicado en la info; requeriria recompilacion |

Comparativa con alternativas de sintesis musical on-device: no disponible en la informacion proporcionada. Modelos como MusicGen, Stable Audio o Riffusion no se mencionan y no se pueden comparar con datos aqui.

## Limitaciones y advertencias

- No es un modelo autonomo: solo incluye los binarios QNN del decodificador VAE; sin el difusor de ACE-Step 1.5 no se puede generar musica de texto a audio.
- Los binarios estan compilados para un SoC concreto (SM8750) y QAIRT 2.52: no funcionan en otros Snapdragon ni en otras versiones de runtime sin recompilar.
- Al ser context binaries propietarios de Qualcomm, no son inspeccionables ni editables; el ajuste de pesos o fine-tuning no es posible en este formato.
- Riesgo de alucinacion: no aplica en el sentido de texto, pero un VAE puede introducir artefactos y perdidas de calidad al decodificar; no hay evaluacion publicada.
- Sesgos: no disponible; dependen del dataset de entrenamiento del modelo original, no documentado en la ficha.
- Licencia MIT heredada del modelo original; conviene verificar los terminos de los pesos GGUF de origen y de QAIRT (el runtime de Qualcomm tiene su propia licencia).
- No hay datos de idioma porque el modelo no procesa texto.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia publica de validacion independiente.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/zelusmeetai/ACE-Step-1.5-Turbo-QNN-SM8750
- Pesos GGUF fuente: https://huggingface.co/Serveurperso/ACE-Step-1.5-GGUF
- Repositorio o paper de ACE-Step: no disponible en la informacion proporcionada
- Documentacion de Qualcomm AI Runtime (QAIRT) y QNN: no disponible en la informacion proporcionada
- Demos: no disponibles en la informacion proporcionada
