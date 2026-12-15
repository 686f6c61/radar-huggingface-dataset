# ScAGI/AGILLM-Binary-906B

## Resumen

AGILLM Binary 906B es un modelo de lenguaje experimental desarrollado por ScAGI que implementa una arquitectura de mezcla de expertos (MoE) con pesos binarios. El modelo destaca por su escala masiva: 560 capas, 1.405 expertos enrutados de forma independiente y 906.266.411.008 pesos binarios de matriz y embedding, lo que lo convierte en uno de los modelos binarios de mayor tamano publicados. El enrutador selecciona un unico experto por token, y la cabeza de prediccion del siguiente token comparte la tabla de embeddings binaria.

El modelo se distribuye como un paquete de inferencia de solo lectura para CPU, con un decodificador nativo en PyTorch que no requiere acceso al hub durante la ejecucion. La arquitectura incluye parametros en coma flotante para escalas, ganancias de normalizacion y enrutadores, asi como compuertas de atencion de contexto largo aprendidas, reinyeccion Dory y una politica de grupo SAT solo para inferencia. El proyecto se presenta explicitamente como experimental, con calidad de salida no validada.

La relevancia actual reside en su enfoque de entrenamiento e inferencia con pesos binarios a escala de cientos de miles de millones de parametros, un area poco explorada frente a los modelos convencionales en FP16/BF16. El repositorio incluye herramientas para entrenamiento nativo con respaldo en disco, verificacion de checkpoints y generacion, aunque no se proporcionan datos de rendimiento ni evaluaciones de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) binaria, 560 capas, 1.405 expertos enrutados |
| Parametros totales | 906.266.411.008 pesos binarios de matriz y embedding (mas parametros en coma flotante para escalas, normalizacion y enrutadores) |
| Parametros activos | Un experto por token (el enrutador selecciona un unico experto) |
| Longitud de contexto | No disponible (se mencionan compuertas de atencion de contexto largo aprendidas, sin cifra concreta) |
| Tipos de cuantizacion | Binaria nativa (signos empaquetados en orden de bits little-endian); parametros auxiliares en F32 SafeTensors |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Paquete de inferencia propietario: 24 shards contiguos que reconstruyen un archivo de matrices de 113.685.626.880 bytes y un archivo de tabla de 206.466.048 bytes; parametros auxiliares en F32 SafeTensors |

## Arquitectura y entrenamiento

AGILLM Binary 906B emplea una arquitectura transformer de mezcla de expertos con pesos binarios. Cada capa contiene expertos enrutados de forma independiente (1.405 en total) y el enrutador selecciona un unico experto por token. La cabeza de prediccion del siguiente token comparte la tabla de embeddings binaria. Los parametros en coma flotante se limitan a escalas, ganancias de normalizacion y enrutadores. El paquete publico incluye ademas compuertas de atencion de contexto largo aprendidas, reinyeccion Dory y una politica de grupo SAT solo para inferencia.

El entrenamiento nativo se realiza con respaldo en disco mediante mapeo de memoria: las latentes del cuerpo ocupan 904.627.486.720 bytes y las de la tabla 1.638.924.288 bytes en disco, con espacio adicional para optimizador y checkpoints. El entrenamiento cicla entre objetivos autorregresivos, de grupo fijo, semi-autorregresivos de grupo variable y de sufijo enmascarado. Se soporta un bloque intermedio compartido que se invoca varias veces (pasadas 2, 3 o 4) recomputando atencion, enrutamiento y salida residual en cada uso, con gradientes binarios sumados entre usos. La recurrencia es una opcion experimental para nuevo entrenamiento y nunca se inyecta en los pesos publicados de 906B. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

## Capacidades

- Generacion de texto autorregresiva mediante decodificador nativo en CPU (modo `ar`).
- Modos semi-autorregresivos de grupo fijo (`sat_fixed`) y grupo variable (`sat_variable`).
- Entrenamiento nativo con respaldo en disco y verificacion de checkpoints.
- Reanudacion de entrenamiento con verificacion de digest de entrada.
- Decodificacion con mapeo de memoria de paquetes de inferencia empaquetados.
- Soporte de contexto largo mediante compuertas de atencion aprendidas (sin cifra concreta disponible).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.
- El modelo no proporciona motor de servicio CUDA ni muestreador de difusion iterativo.

## Casos de uso

- Investigacion sobre modelos binarios a gran escala: el modelo sirve como referencia para estudiar el comportamiento de pesos binarios en arquitecturas MoE de cientos de miles de millones de parametros, con herramientas de entrenamiento y verificacion incluidas.
- Validacion de pipelines de checkpoint y reanudacion: el flujo nativo de entrenamiento, guardado, verificacion y reanudacion permite probar infraestructura de entrenamiento distribuido y respaldo en disco antes de escalar a modelos mayores.
- Experimentacion con decodificacion semi-autorregresiva: los modos `sat_fixed` y `sat_variable` permiten comparar estrategias de generacion no autorregresiva frente al modo `ar` en un entorno controlado.
- Pruebas de reconstruccion de paquetes de inferencia: el comando `reassemble` con verificacion SHA256 permite validar integridad de shards y metadatos en entornos de despliegue aislados sin acceso al hub.
- Evaluacion de politicas de enrutamiento de expertos: con 1.405 expertos y seleccion unica por token, el modelo es adecuado para estudiar balanceo de carga y especializacion de expertos en modelos binarios.
- Docencia e investigacion academica sobre cuantizacion binaria: el codigo de referencia en PyTorch, con presets reducidos (`moe-smoke` de 5 capas y 12 expertos), permite reproducir el ciclo completo en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la calidad de salida es experimental y que las pruebas sinteticas con el preset reducido no establecen habilidad linguistica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El decodificador empaquetado esta disenado para CPU con mapeo de memoria y expansion de pequenos mosaicos de signos; no se documenta requisito de VRAM para GPU.
- GPU recomendadas: no disponible. El entrenamiento nativo acepta `--device cuda`, pero la model card advierte que el plan de almacenamiento no verifica capacidad de acelerador ni throughput de entrenamiento.
- Cabe en GPU de consumo: no disponible; el diseno de referencia prioriza CPU y espacio de trabajo acotado.
- Opciones de despliegue: script nativo `agillm.py` (modos `train`, `infer`, `plan`, `reassemble`, `packed`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Almacenamiento: se requieren al menos 115 GB libres adicionales al snapshot descargado para reconstruir el paquete de inferencia; el entrenamiento nativo a tamano completo necesita 904.627.486.720 bytes de latentes del cuerpo mas 1.638.924.288 bytes de latentes de tabla, mas espacio para optimizador y checkpoints.
- Latencia y throughput: no disponibles. La model card advierte que el decodificador empaquetado puede ser muy lento porque hashea el paquete completo al abrirlo y recalcula el prefijo.

## Comparativa con modelos similares

No disponible. No se proporcionan modelos comparables en la informacion disponible, y el modelo se presenta como experimental sin evaluaciones publicadas frente a alternativas.

## Limitaciones y advertencias

- Calidad de salida experimental: la model card declara explicitamente que la calidad es experimental y que las pruebas sinteticas no establecen habilidad linguistica.
- Sin datos de evaluacion: no hay benchmarks, evaluaciones de idioma ni validacion de capacidades publicadas.
- Licencia no disponible: no se especifica licencia, por lo que el uso comercial queda sin marco legal claro.
- Idiomas no disponibles: no se documenta cobertura linguistica; se indica pasar IDs del tokenizador `o200k_base` para inferencia completa, con ID 200063 reservado para la mascara.
- Riesgo de alucinacion: no evaluado; al no haber benchmarks ni validacion, el riesgo es desconocido.
- Sesgos: no documentados.
- Limitaciones de contexto: se mencionan compuertas de atencion de contexto largo sin cifra concreta de ventana.
- Rendimiento de inferencia: el decodificador empaquetado prioriza claridad y espacio acotado, hashea el paquete completo al abrir y recalcula el prefijo, por lo que puede ser muy lento; no se suministra motor de servicio CUDA.
- Seguridad de checkpoints: los checkpoints de entrenamiento nativo contienen estado del optimizador y magnitudes latentes; solo deben usarse checkpoints de confianza. El paquete de inferencia no incluye esos valores.
- Salidas fuera de vocabulario: algunos IDs de salida con relleno pueden quedar fuera del vocabulario de un tokenizador de texto.
- Recurrencia: es una opcion experimental para nuevo entrenamiento y nunca se inyecta en los pesos publicados de 906B; un ciclo exitoso no implica mejora de perdida.
- Requisitos de entorno: Python 3.11 o superior, NumPy, PyTorch reciente, Linux y sistema de archivos POSIX local; no se requiere acceso al hub durante la ejecucion.

## Enlaces

- Hugging Face: https://huggingface.co/ScAGI/AGILLM-Binary-906B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
