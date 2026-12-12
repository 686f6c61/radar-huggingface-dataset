# YNSScarSaiyan/nys-sft-public

## Resumen

NYS (Sparse Kuramoto EqProp) es un artefacto de investigacion experimental desarrollado por Dakuwon Moody (YNSScarSaiyan) bajo el paraguas de Saiyan Corp. No es un transformer: se describe como un "organismo de osciladores acoplados" donde fases, amplitudes, frecuencias naturales y un grafo disperso de acoplamiento codifican simultaneamente lenguaje, bits de compilador e identificadores de tramas de voz sobre un unico grafo de 5.000.000 de nodos con 512 aristas CSR por nodo. El entrenamiento nativo se realiza mediante Equilibrium Propagation (RK4 en fase libre, ramas libre/empujada en el mismo momento y actualizacion contrastiva de la matriz de acoplamiento) sin retropropagacion ni objetivo de entropia cruzada.

El modelo se distribuye como un checkpoint SFT publico con licencia MIT, en ingles, y un repositorio de 83,4 GB. La relevancia actual es fundamentalmente metodologica: propone una via de entrenamiento alternativa a la retropropagacion clasica, con soporte para aceleradores AMD (HIP, MI300X/MI325X), CUDA (A100) y compilacion SYCL para Intel. No obstante, el propio autor lo califica explicitamente como artefacto de investigacion no validado para produccion.

El estado publicado (snapshot de 2026-10-09) indica un adaptador de contexto de memoria dispersa indexada con capacidad de 16.777.216 identificadores de token NYS congelados, aunque el autor aclara que no se trata de una ventana de atencion densa de 16M tokens ni de una prueba de comprension de lenguaje a esa longitud. El paso nativo observado era 2.213.680, con objetivo absoluto de parada en 7.075.000.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo de osciladores de Kuramoto acoplados y dispersos (no transformer), con cabeza de contexto dispersa separada; entrenamiento por Equilibrium Propagation |
| Parametros totales | No disponible como cifra unica; grafo nativo de 5.000.000 de nodos con 512 aristas CSR por fila; cabeza de contexto de 1.049.136 parametros (1.048.576 features hash + 560 features legacy) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Capacidad de memoria de 16.777.216 identificadores de token NYS congelados; prompt nativo maximo de 127 identificadores (hasta 12 recuperados con limites de palabra + 96 mas recientes + encuadre de rol) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | No disponible (repositorio de 83,4 GB; libreria nys-thermodynamic) |

## Arquitectura y entrenamiento

La arquitectura nativa es un grafo disperso de osciladores de Kuramoto con 5.000.000 de nodos y 512 aristas CSR por nodo, donde cada nodo posee fase, amplitud y frecuencia natural, y la matriz de acoplamiento K define la dinamica. El entrenamiento se realiza por Equilibrium Propagation: primero una fase libre integrada con RK4, despues ramas libre y empujada en el mismo momento temporal, y finalmente una actualizacion contrastiva de K. No hay retropropagacion ni objetivo de entropia cruzada. Un profesor Qwen3-4B (revision 1cfa9a7208912126459214e8b04321603b3df60c) ejecutado en GPU con PyTorch/Transformers proporciona las probabilidades proyectadas que actualizan la cabeza de contexto, pero el autor subraya que eso no convierte al grafo nativo en un transformer.

La cabeza de contexto es un mecanismo separado de memoria lexica dispersa: las prompts representadas se indexan en un almacen SQLite de ocurrencias lexicas ordenadas en el host, y la cabeza puntua candidatos mediante un backend numerico seleccionable (CPU, CUDA, HIP o SYCL). La recuperacion esta acotada a 32 unidades lexicas de consulta, 128 ocurrencias por senal y 4.096 identificadores candidatos; el agotamiento del presupuesto provoca abstencion registrada de la inyeccion de evidencia. La recuperacion ocurre antes de que existan objetivos del profesor, y las proyecciones rechazadas se descartan sin actualizar ninguno de los dos modelos. La cabeza usa equilibrios analiticos libre/empujado de una energia cuadratica con actualizaciones contrastivas dispersas, decaimiento y recorte, distinta de la dinamica RK4 del grafo nativo. Los checkpoints requieren emparejamiento logico entre grafo nativo y cabeza.

## Capacidades

- Generacion de texto en ingles mediante el grafo nativo de osciladores, con la cabeza de contexto aportando evidencia recuperada.
- Memoria de contexto larga mediante indice lexico disperso en host, con hasta 16.777.216 identificadores de token NYS congelados como capacidad de almacenamiento.
- Recuperacion de evidencia con limites de palabra explicitos y abstencion registrada cuando se agota el presupuesto de recuperacion.
- Procesamiento de senales de voz: el autor menciona "voice-crystal" y "speech-vocoder" entre las etiquetas, e identificadores de tramas de voz sobre el mismo grafo.
- Codificacion de "compiler bits" sobre el mismo grafo compartido con lenguaje y voz.
- Entrenamiento sin retropropagacion ni entropia cruzada (Equilibrium Propagation con actualizacion contrastiva).
- Soporte de multiples backends numericos: CPU, CUDA (validado en A100), HIP (validado en MI325X) y compilacion SYCL (runtime Intel no demostrado).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas a ingles segun la model card.
- Modo thinking explicito: no disponible.

## Casos de uso

- Investigacion en metodos de entrenamiento alternativos a la retropropagacion: el modelo sirve como banco de pruebas reproducible para Equilibrium Propagation con grafos de osciladores, con checkpoints cada 5.000 pasos nativos y linaje publico fijado a un commit concreto.
- Estudio de memoria dispersa de largo alcance: el adaptador de contexto con indice SQLite y cabeza de 1.049.136 parametros permite experimentar con recuperacion acotada, abstencion por presupuesto y aislamiento de filas sin cargar el indice completo en VRAM.
- Validacion de portabilidad entre aceleradores: los workflows de compilacion y las pruebas de runtime en A100 (CUDA) y MI325X (HIP) permiten comparar comportamiento numerico entre plataformas; util para equipos que evaluan heterogeneidad de hardware.
- Experimentos de representacion multimodal unificada: lenguaje, bits de compilador y tramas de voz sobre un mismo grafo de 5.000.000 de nodos permiten estudiar interferencia y transferencia entre dominios en una sola estructura.
- Docencia y divulgacion de fisica computacional aplicada a IA: la formulacion explicita con fases, amplitudes, frecuencias y acoplamiento CSR facilita explicar dinamica de osciladores y propagacion de equilibrio con codigo abierto (MIT).
- Reproduccion de linajes experimentales: el emparejamiento obligatorio de checkpoints nativo/cabeza y los contadores de recuperacion permiten auditar la evolucion del entrenamiento y detectar reinicios silenciosos.
- Pruebas de infraestructura de recuperacion lexica: la implementacion con limites (32 unidades de consulta, 128 ocurrencias por senal, 4.096 candidatos) sirve para evaluar estrategias de recuperacion con presupuesto estricto en entornos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye contadores de entrenamiento (paso nativo 2.213.680, 4.954 actualizaciones acumuladas de la cabeza, 60.958 identificadores recuperados inyectados, 449.537 identificadores fuente procesados) y aclara explicitamente que los contadores de entrenamiento y el valor de contraste no constituyen evidencia de precision ni de generalizacion. Los informes adjuntos son de fixture fijo en CPU y de generalizacion congelada, descritos como controles solo de grafo, no como pruebas de calidad del adaptador de contexto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 83,4 GB y la model card no publica requisitos de memoria para inferencia.
- GPU validadas en runtime: AMD Instinct MI325X (HIP) y NVIDIA A100 (CUDA). El autor menciona tambien MI300X entre las etiquetas.
- Runtime Intel GPU: no demostrado; solo existe compilacion SYCL verificada en CI, lo que no equivale a validacion de ejecucion.
- Cabe en GPU de consumo: no disponible. No se documenta soporte para RTX 4090 u otras GPU consumer.
- Opciones de despliegue: la libreria propia nys-thermodynamic con backends CPU, CUDA, HIP y SYCL; no se mencionan vLLM, llama.cpp, Ollama ni TGI. El indice de contexto reside en SQLite en host, no en memoria de GPU.
- Latencia y throughput estimados: no disponibles.
- Almacenamiento: el checkpoint publico requiere al menos 83,4 GB de espacio, mas el indice lexico en host.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Estado |
|---|---|---|---|---|---|
| NYS Sparse Kuramoto EqProp | Grafo de 5.000.000 de nodos + cabeza de 1.049.136 parametros | Capacidad de 16.777.216 IDs; prompt nativo de 127 IDs | Osciladores de Kuramoto con Equilibrium Propagation, sin backprop | MIT | Experimental, no validado para produccion |
| Qwen3-4B (profesor del propio sistema) | 4.000 millones (aprox.) | No disponible en la informacion | Transformer denso con entrenamiento convencional | No disponible en la informacion | Modelo publicado y utilizable |
| Alternativas de investigacion sin retropropagacion (p. ej. modelos basados en equilibrio o energia) | No disponible | No disponible | Metodos alternativos de entrenamiento | No disponible | No disponible |

La comparacion directa con modelos de la misma categoria es dificil porque NYS no es un transformer y no publica metricas de calidad. El unico punto de referencia interno es Qwen3-4B, usado como profesor en GPU, que opera con una arquitectura y un paradigma de entrenamiento completamente distintos. No se dispone de datos para establecer una comparativa de rendimiento cuantitativa.

## Limitaciones y advertencias

- Artefacto de investigacion experimental: el autor lo declara explicitamente no validado como chatbot de produccion.
- La capacidad de 16.777.216 identificadores no equivale a una ventana de atencion densa de 16M tokens ni demuestra comprension de lenguaje a esa longitud; la mayoria de prompts reales son mucho mas cortos.
- El prompt nativo efectivo esta limitado a 127 identificadores, de los cuales hasta 12 son recuperados y 96 son los mas recientes.
- Los identificadores de contexto son tokens NYS congelados, no tokens del tokenizer de Qwen; no son intercambiables con otros modelos.
- Solo soporta ingles.
- No hay evidencia publicada de precision ni de generalizacion; los contadores de entrenamiento y el valor de contraste no son metricas de calidad.
- Riesgo de alucinacion: no evaluado ni documentado en la informacion disponible.
- Sesgos conocidos: no documentados; el corpus incluye YNSScarSaiyan/nys-corpus y HuggingFaceH4/ultrachat_200k, sin analisis de sesgo publicado.
- La recuperacion puede agotar su presupuesto (32 unidades de consulta, 128 ocurrencias por senal, 4.096 candidatos) y abstenerse de inyectar evidencia, especialmente con senales comunes o repetidas.
- El guardado y la reanudacion exigen emparejamiento logico entre checkpoint nativo y cabeza; un desajuste puede invalidar el estado aprendido.
- El runtime en GPU Intel no esta demostrado; solo existe compilacion SYCL en CI.
- Licencia MIT: permite uso comercial, pero el estado experimental y la ausencia de validacion desaconsejan cualquier despliegue en produccion sin evaluacion propia.
- El repositorio de 83,4 GB y la dependencia de un indice SQLite en host implican requisitos de infraestructura no triviales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YNSScarSaiyan/nys-sft-public
- Codigo fuente fijado (commit df0024a30542b57d7946ea39fd453ace6180ee58): https://github.com/dakuwonmoody-lab/nys/tree/df0024a30542b57d7946ea39fd453ace6180ee58/NYS
- Workflow de backend (CI): https://github.com/dakuwonmoody-lab/nys/actions/runs/37933671238
- Guia de implementacion y build del context slot: https://github.com/dakuwonmoody-lab/nys/blob/df0024a30542b57d7946ea39fd453ace6180ee58/NYS/context_slot/README.md
- Profesor Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Dataset del corpus: https://huggingface.co/datasets/YNSScarSaiyan/nys-corpus
- Dataset UltraChat 200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
