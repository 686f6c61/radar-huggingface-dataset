# omko-ai/Inkling-2-Mini-PTL-OV

## Resumen

Inkling-2-Mini-PTL-OV es una compilación cuantizada a 2 bits del modelo Inkling-2-Mini, un transformer de arquitectura Mixture of Experts (MoE) con 26.000 millones de parámetros desarrollado por Thinking Machines Lab. Esta versión la publica omko-ai y está específicamente optimizada para ejecutarse en la GPU integrada Arc B390 de los procesadores Intel Core Ultra serie 3 (Panther Lake), utilizando el runtime `omko` sobre OpenVINO 2026.4.1. El objetivo es permitir la inferencia local de un modelo MoE de gran tamaño en hardware de consumo integrado, sin necesidad de GPUs dedicadas.

El modelo base Inkling-2-Mini acepta entrada de texto e imágenes; esta compilación, en cambio, es solo de texto. La cuantización omko-2bit reduce el peso de 20,2 GB del modelo original a 8,9 GB, con una precisión media del 82,4 % en seis benchmarks frente al 86,9 % del original, lo que supone una pérdida de unos 4,5 puntos porcentuales. El contexto se mantiene en 65.536 tokens y el pico de memoria durante la inferencia es de 17,2 GB.

La relevancia de esta ficha radica en que ejemplifica la tendencia de llevar modelos MoE de escala media a NPUs e iGPUs mediante cuantización agresiva y runtimes especializados. La licencia OOML v1.0 (Omko Open Model License) del artefacto cuantizado, distinta de la Apache 2.0 del modelo base, es un factor clave a evaluar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) |
| Parametros totales | 26.000 millones (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantizacion | 2 bits (omko-2bit); el ecosistema ofrece tambien IQ2_XXS, Q2_K, IQ3_XXS, AD-IQ2_M, AD-IQ2_XXS y UD-Q2_K_XL |
| Idiomas soportados | Ingles (en) |
| Licencia | OOML v1.0 (Omko Open Model License) para este artefacto; el modelo base es Apache 2.0 |
| Formato de pesos | OpenVINO (runtime omko); existe build GGUF separada |
| Tamano del repositorio | 9,0 GB |
| Memoria pico en inferencia | 17,2 GB |
| Hardware objetivo | Intel Core Ultra serie 3 (Panther Lake), GPU Arc B390 |
| Sistema operativo | Linux, Ubuntu 24.04 o superior |
| Runtime | omko 0.6.4 con OpenVINO 2026.4.1 |
| Entrada | Solo texto (el modelo base tambien acepta imagenes) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer con arquitectura Mixture of Experts de 26.000 millones de parametros totales, desarrollado por Thinking Machines Lab. La model card de esta compilacion no detalla el numero de parametros activos por token, la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifica si emplea innovaciones como decodificacion especulativa o atencion lineal. Toda esa informacion deberia consultarse en la model card del modelo original.

La contribucion tecnica de este repositorio es la cuantizacion a 2 bits (omko-2bit) y su empaquetado para OpenVINO, junto con kernels GPU propios de Omko y un driver de GPU Intel (26.22.38646.4) incluido para maquinas sin driver. El proceso de cuantizacion logra 8,9 GB de peso con una precision media del 82,4 % en seis benchmarks, superando a otras compilaciones de 2 bits de mayor tamano como bartowski IQ2_XXS (10,3 GB, 81,4 %) o ISTA IQ3_XXS (10,6 GB, 81,4 %). La compilacion incluye un archivo `omko.json` con el sha256 de cada fichero para verificar la integridad.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento de varios pasos y matematicas, segun los benchmarks reportados (AIME 2025, HMMT febrero 2025 y febrero 2026).
- Generacion de codigo, evaluada en LiveCodeBench v6.
- Conocimiento general y cientifico, medido en MMLU-Pro y GPQA Diamond.
- Contexto largo de hasta 65.536 tokens para conversaciones multi-turno y documentos extensos.
- Capacidad multilingue limitada al ingles.
- No soporta entrada de imagenes en esta compilacion (el modelo base si lo hace).
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta modo thinking ni etiquetas think en la informacion disponible.

## Casos de uso

- Asistente conversacional local en portatiles con Panther Lake: el modelo se ejecuta en la iGPU Arc B390 con 17,2 GB de pico de memoria, lo que permite tener un asistente privado sin conexion a la nube en equipos de gama alta con 32 GB de RAM.
- Razonamiento matematico y cientifico en el dispositivo: adecuado para resolver problemas de nivel competitivo (AIME, HMMT) en entornos educativos o de investigacion donde los datos no pueden salir de la maquina.
- Generacion de codigo en estaciones de trabajo sin GPU dedicada: con 65.536 tokens de contexto puede procesar archivos y repositorios medianos y mantener conversaciones sobre el codigo.
- Analisis de documentos largos en local: informes, contratos o articulos de hasta decenas de miles de tokens, con la ventaja de que el contenido no abandona el equipo.
- Prototipado y evaluacion de modelos MoE en hardware Intel: util para desarrolladores que quieran medir el rendimiento de un MoE de 26B en iGPU antes de invertir en hardware dedicado.
- Despliegue en entornos con requisitos de privacidad estrictos: al ejecutarse completamente en local y en ingles, encaja en flujos de trabajo internos donde no se permite el envio de datos a APIs externas.
- Educacion e investigacion sobre cuantizacion: el repositorio incluye comparativas de precision frente a otras compilaciones de 2 bits, lo que lo convierte en un caso de estudio para evaluar el impacto de la cuantizacion agresiva.

## Benchmarks y rendimiento

La model card reporta la precision media en seis benchmarks (GPQA Diamond, MMLU-Pro, AIME 2025, HMMT febrero 2025, HMMT febrero 2026 y LiveCodeBench v6) para distintas compilaciones de baja precision:

| Compilacion | Tamano (GB) | Precision media |
|---|---|---|
| AtomicChat AD-IQ2_M | 8,7 | 72,7 % |
| omko-2bit (esta compilacion) | 8,9 | 82,4 % |
| Unsloth UD-Q2_K_XL | 9,1 | 75,7 % |
| bartowski IQ2_XXS | 10,3 | 81,4 % |
| AtomicChat AD-IQ2_XXS | 10,4 | 76,4 % |
| ISTA IQ3_XXS | 10,6 | 81,4 % |
| Modelo original | 20,2 | 86,9 % |

No se desglosan los resultados por benchmark individual ni se comparan con modelos de otros fabricantes en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria compartida estimada: 17,2 GB de pico durante la inferencia; el modelo pesa 8,9 GB en disco.
- GPU objetivo: Intel Arc B390 integrada en procesadores Intel Core Ultra serie 3 (Panther Lake).
- No esta pensado para GPUs dedicadas NVIDIA o AMD; para esas plataformas existe la build GGUF en llama.cpp.
- Sistema operativo: Linux, Ubuntu 24.04 o superior.
- Runtime: omko 0.6.4, que instala OpenVINO 2026.4.1; se instala con pipx.
- Driver de GPU: se incluye el driver Intel 26.22.38646.4 para maquinas sin driver, instalable sin permisos de administrador.
- Tiempo de carga: unos 50 segundos la primera vez y unos 10 segundos en ejecuciones posteriores.
- Latencia y throughput: no se proporcionan cifras de tokens por segundo en la informacion disponible.
- Opciones de despliegue: `omko chat` para conversacion interactiva y `omko doctor` para diagnostico del entorno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision media (6 benchmarks) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-PTL-OV (omko-2bit) | 26B MoE | 65.536 | 82,4 % | OOML v1.0 | Hugging Face, runtime omko |
| Inkling-2-Mini original | 26B MoE | no disponible | 86,9 % | Apache 2.0 | Hugging Face |
| Inkling-2-Mini llama.cpp GGUF (Omko IQ2_XXS / Q2_K) | 26B MoE | no disponible | no disponible | OOML v1.0 | Hugging Face, llama.cpp |
| Otras compilaciones de 2 bits del mismo modelo (bartowski, Unsloth, ISTA, AtomicChat) | 26B MoE | no disponible | 72,7 % - 81,4 % | segun autor | Hugging Face |

No se dispone de datos para comparar con modelos de otros fabricantes de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2 bits reduce la precision media en unos 4,5 puntos porcentuales respecto al modelo original (82,4 % frente a 86,9 %), con posible degradacion adicional en tareas especificas no cubiertas por los seis benchmarks.
- El modelo solo procesa texto en esta compilacion; ha perdido la capacidad de entrada de imagenes del modelo base.
- Solo soporta ingles, lo que limita su uso en castellano u otros idiomas.
- La licencia OOML v1.0 es distinta de la Apache 2.0 del modelo base y puede imponer restricciones adicionales al uso comercial; es imprescindible revisar los archivos LICENSE y NOTICE antes de desplegarlo en produccion.
- El hardware esta restringido a Panther Lake con GPU Arc B390 y Ubuntu 24.04 o superior; no funciona en otras plataformas sin usar la build GGUF alternativa.
- El pico de memoria de 17,2 GB exige equipos con suficiente RAM compartida; en configuraciones con menos memoria podria fallar la carga.
- No se documentan sesgos conocidos ni tasas de alucinacion en la informacion disponible.
- No se documenta soporte de tool calling, agentes o modo thinking, lo que limita su uso en pipelines agenticos.
- El modelo base es de noviembre de 2026 y esta compilacion de diciembre de 2026; la informacion sobre entrenamiento y datos es escasa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/omko-ai/Inkling-2-Mini-PTL-OV
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Build GGUF para llama.cpp: https://huggingface.co/omko-ai/Inkling-2-Mini-llama_cpp-GGUF
- Perfil del autor: https://huggingface.co/omko-ai
- OpenVINO: https://github.com/openvinotoolkit/openvino
- Driver Intel compute runtime: https://github.com/intel/compute-runtime
