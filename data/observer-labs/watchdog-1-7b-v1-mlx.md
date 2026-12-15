# observer-labs/watchdog-1.7b-v1-MLX

## Resumen

watchdog-1.7b-v1-MLX es la version cuantizada en 4 bits (formato MLX) del modelo watchdog-1.7b-v1, un ajuste fino mediante LoRA sobre LiquidAI/LFM3-1.7B orientado a analisis de seguridad defensiva (blue team) en entornos inalambricos y de red. Lo publica Observer Labs (Observer.to) y esta pensado para leer un unico registro diagnostico, ya sea una ventana de sondeo pasivo Wi-Fi/BLE o una situacion sintetica de red, y emitir una evaluacion estructurada bajo el denominado contrato v3.

El modelo no es un clasificador ni un generador de JSON o de llamadas a herramientas: es un modelo de razonamiento que produce un informe con veredicto (benign, suspicious o hostile), nivel de confianza, clase de actor y seis secciones fijas, ademas de notas de trabajo en el canal de razonamiento. Su relevancia radica en que convierte registros tecnicos de seguridad en evaluaciones con estructura predecible y alta trazabilidad (grounding de direcciones MAC del 0,992), algo poco comun en modelos de 1,7B parametros.

La version MLX esta cuantizada en 4 bits afines (grupo de 64, 4,503 bits por peso, 928 MB en `model.safetensors`) para Apple Silicon, con el adaptador LoRA ya fusionado en los pesos. El modelo base es LFM3-1.7B de LiquidAI, con contexto declarado de 4096 tokens en la receta de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 (modelo base LiquidAI/LFM3-1.7B); no se detalla la arquitectura interna en la informacion disponible |
| Parametros totales | 1,7B (modelo base); el adaptador LoRA tiene 16,5M parametros entrenables (0,94%) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens (max_seq usado en entrenamiento) |
| Tipos de cuantizacion | MLX 4-bit affine, group size 64 (4,503 bits por peso); base entrenada en NF4 4-bit |
| Idiomas soportados | ingles (en) |
| Licencia | lfm-open-license-v1.0 (licencia "other" segun metadatos) |
| Formato de pesos | safetensors (MLX), `model.safetensors` de 928 MB; tamano del repo 1,0 GB |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-1.7B congelado en cuantizacion NF4 de 4 bits, sobre el que se entrena un adaptador LoRA de rango 16, alpha 32 y dropout 0,05 aplicado a las proyecciones lineales de atencion, MLP y short-conv. El adaptador suma 16,5M parametros entrenables, un 0,94% del total. La receta emplea 3 epocas, 249 pasos de optimizador (83 por epoca), tasa de aprendizaje 1e-4, warmup de 10 pasos, batch 1 con acumulacion de gradiente 8, precision fp16, AdamW paginado de 8 bits y checkpointing de gradiente, con contexto de 4096 tokens.

El corpus es el Observer Labs v3 unificado: 661 filas de entrenamiento y 96 de validacion, 2.437.243 tokens de entrenamiento. Se compone de 720 prompts de sondeo inalambrico y 60 prompts de diagnostico/CCTV; tras descartar 18 por falta de grounding de MAC y 5 por superar 4096 tokens, quedan 757 filas. Los prompts inalambricos se construyen a partir de una exportacion real de WiGLE de Seattle (conjunto de radios, SSID/BSSID, canal, seguridad, prefijo de fabricante, mejor RSSI y geometria de recorrido reales; la presencia por tick y el jitter de ±1,4 dB son sinteticos). El entrenamiento se ejecuto en una unica Kaggle T4 durante 199,5 minutos (205,4 minutos de reloj) con un pico de 9,0 GiB de memoria. La perdida final fue de 0,8859 en entrenamiento y 0,5797 en evaluacion en la epoca 3.

La conversion a MLX 4-bit no se ha evaluado por separado frente al adaptador; las metricas publicadas corresponden al adaptador medido. El modelo requiere `mlx-vlm>=0.7.11` (ninguna version publicada de `mlx-lm` carga LFM3 todavia) y se probo con mlx-vlm 0.8.4 en un Apple M1 con carga y generacion greedy de humo correctas.

## Capacidades

- Generacion de texto y razonamiento estructurado sobre registros de seguridad defensiva.
- Emision de un informe bajo contrato v3 con veredicto (benign, suspicious, hostile), confianza (firm, provisional), clase de actor (opportunistic, commodity-tooling, motivated-local, insider, misconfig, interference) y seis secciones: Assessment, What the record shows, Reading it, Who or what this is, What to do y Handoff.
- Notas de trabajo en el canal de razonamiento (etiquetas think) que documentan que se comprobo, las lecturas en competencia, el discriminador y por que la banda no es una mas alta o mas baja.
- Analisis de escenarios inalambricos: evil twins, rogue APs, rastreadores BLE, drones, sondas decoy, MITM/spoofing, sniffing de paquetes y ataques de credenciales.
- Analisis de escenarios de red: C2 web, movimiento lateral, exfiltracion de datos y casos de defensa de video en red/CCTV.
- Grounding de direcciones MAC citadas frente al registro de entrada (tasa medida de 0,992).
- No es un clasificador ni un modelo de contrato JSON o de llamadas a herramientas; no se documentan capacidades de vision, audio ni tool calling.

## Casos de uso

- Triage de alertas inalambricas en una SOC: el modelo recibe una ventana de sondeo Wi-Fi/BLE con radios declaradas, tabla de SSID/BSSID, hallazgos y pregunta del propietario, y devuelve un veredicto con confianza y justificacion numerica. Es adecuado porque su salida estructurada permite enrutar alertas automaticamente y su grounding de MAC (0,992) reduce citas inventadas.
- Revision de puntos de acceso sospechosos (evil twin, rogue AP): el modelo compara lecturas y propone la medicion que separa explicaciones, lo que ayuda a decidir si escalar o descartar antes de desplazar a un tecnico.
- Analisis de rastreadores BLE y drones en instalaciones: con registros de sondeo pasivo, el modelo emite una evaluacion con clase de actor y un parrafo de handoff en lenguaje llano para el propietario no tecnico.
- Deteccion de configuraciones erroneas que parecen benignas: la clase de actor incluye `misconfig` y el modelo documenta explicitamente lo que el registro no puede mostrar, util para evitar falsos positivos en auditorias.
- Diagnostico de incidentes de red (C2 web, movimiento lateral, exfiltracion): a partir de lineas de registro y entorno, el modelo produce hipotesis ordenadas de mejor a peor y un disparador de escalado en la seccion What to do.
- Defensa de CCTV y video en red: el corpus incluye 10 casos de defensa de video en red, por lo que el modelo puede evaluar registros de ese dominio con el mismo contrato de salida.
- Generacion de handoff para clientes: la seccion Handoff entrega un parrafo en lenguaje llano util para informes a propietarios de red no tecnicos, reduciendo el trabajo de traduccion del analista.
- Prototipado local en Apple Silicon: al estar en MLX 4-bit (928 MB), permite ejecutar el analisis en un portatil con chip Apple sin GPU dedicada, adecuado para demos y validacion de flujos antes de desplegar en servidor.

## Benchmarks y rendimiento

Evaluacion del adaptador (no de la conversion MLX) sobre 96 filas holdout v3 no vistas, con decodificacion greedy y el mismo base 4-bit para ambos modelos (37,3 minutos en una Kaggle T4). Mezcla esperada: 44 benign, 36 suspicious, 16 hostile.

| Metrica | Base | watchdog-1.7b-v1 |
|---|---:|---:|
| Informe parseable (veredicto + confianza presentes) | 0,021 | 1,000 |
| Seis secciones presentes | 0,000 | 0,833 |
| Alcanza `## Handoff` | 0,000 | 0,833 |
| Precision de veredicto frente al profesor | — (solo 2 parseados) | 0,604 |
| Precision de confianza frente al profesor | — | 0,625 |
| Precision de clase de actor frente al profesor | — | 0,729 |
| MAE de veredicto (benign=0 ... hostile=2) | — | 0,458 |
| Discriminacion (media hostile menos benign) | 0,000 | 0,670 |
| Sobre-llamada (benign esperado a suspicious/hostile) | — | 0,409 |
| Sub-llamada (hostile esperado a benign/suspicious) | — | 0,625 |
| Grounding (MAC citadas presentes en el registro) | 0,999 | 0,992 |
| NLL en holdout, 114.549 tokens (30 filas) | 3,4536 | 0,5424 |

Mezcla de predicciones del adaptador en las 96 filas: benign 37, suspicious 48, hostile 11. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el archivo de pesos MLX 4-bit ocupa 928 MB (repo de 1,0 GB); el entrenamiento del adaptador alcanzo un pico de 9,0 GiB en una Kaggle T4, pero no se publica el pico de inferencia.
- GPU recomendadas: no se especifican GPU dedicadas; el formato MLX esta orientado a Apple Silicon y se probo en un Apple M1. El adaptador se entreno en una Kaggle T4.
- Cabe en hardware de consumo: si, en equipos Apple Silicon con MLX (probado en M1); no se documenta soporte en GPU consumer NVIDIA para esta conversion concreta.
- Opciones de despliegue: `mlx-vlm>=0.7.11` (probado con 0.8.4), con el comando `python -m mlx_vlm.generate --model ./ --prompt ... --max-tokens 60 --temperature 0 --trust-remote-code`. Ninguna version publicada de `mlx-lm` carga LFM3 todavia.
- Latencia y throughput: no disponibles. La evaluacion del adaptador en Kaggle T4 tardo 37,3 minutos para 96 filas con un tope de 1200 tokens por generacion.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la informacion disponible. Como referencia estructural, el propio modelo base LiquidAI/LFM3-1.7B se incluye en la tabla de benchmarks como linea base, con 1,7B parametros, el mismo contexto de 4096 tokens y la misma licencia lfm-open-license-v1.0, pero sin el adaptador de seguridad (informe parseable 0,021 frente a 1,000). No hay datos de otros modelos de analisis de seguridad comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgo de calibracion conocido: infravalora casos hostile (sub-llamada 0,625; solo 11 de 96 predicciones son hostile) y sobre-llama algunos lookalikes benignos (sobre-llamada 0,409).
- Un 16,7% de las generaciones no alcanza `## Handoff` dentro del tope de evaluacion de 1200 tokens; la estructura completa y el handoff comparten esa tasa (0,833).
- El grounding es alto (0,992), pero el autor advierte que las bandas deben tratarse como una opinion a verificar, no como un veredicto autoritativo.
- Precision de veredicto frente al profesor de solo 0,604 y de confianza de 0,625: no es fiable como clasificador autonomo sin revision humana.
- Solo soporta ingles; no hay capacidades multilingues declaradas.
- Contexto limitado a 4096 tokens; los registros mas largos se descartan en el corpus de entrenamiento.
- La licencia lfm-open-license-v1.0 es "other": deben revisarse sus terminos antes de uso comercial, ya que la informacion disponible no detalla las restricciones.
- La conversion MLX 4-bit no se ha evaluado por separado frente al adaptador; las metricas publicadas pueden no reflejar exactamente el comportamiento de esta version cuantizada.
- Requiere `mlx-vlm>=0.7.11` y `--trust-remote-code`; no hay carga mediante `mlx-lm` en versiones publicadas.
- No es un clasificador ni un generador de JSON o de llamadas a herramientas: no debe integrarse esperando salida JSON estricta sin post-procesado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/observer-labs/watchdog-1.7b-v1-MLX
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
- Organizacion Observer Labs: https://huggingface.co/observer-labs
- Sitio del autor: https://observer.to
- Kernel de evaluacion: aliciajgonzalez/watchdog-1-7b-v1-eval (referenciado en la model card; no se proporciona URL directa)
