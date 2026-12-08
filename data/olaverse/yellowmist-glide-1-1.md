# olaverse/YellowMIST-Glide-1.1

## Resumen

YellowMIST Glide 1.1 es un modelo de prediccion de la siguiente palabra o frase disenado para autocompletado de teclado en dispositivo (on-device). Lo desarrolla olaverse y se distribuye bajo licencia Apache 2.0. El modelo se apoya en la base YellowMIST Decoder "Dew" (`dew-1-hybrid`), una arquitectura hibrida compuesta por 4 capas causales Gated DeltaNet y 2 capas de atencion, con aproximadamente 15M de parametros por modelo. La version 1.1 empaqueta un modelo por grupo de escritura o region (12 carpetas: `WA`, `ESA`, `AMR`, `AP`, `EU`, `AR`, `INN`, `INS`, `CY`, `ET`, `OA`, `SEA`) que en conjunto cubren 479 idiomas.

El problema que resuelve es concreto: reducir las pulsaciones de teclado que necesita un usuario al escribir, sugiriendo la siguiente palabra o frase que se puede aceptar con la tecla Tab. En la libreria `yellowmist`, Glide 1.1 sirve 427 idiomas; los 48 restantes se mantienen en Glide 1.0 porque esta version ahorra claramente mas pulsaciones en el benchmark. El modelo se distribuye en formato ONNX (int8 y fp32) con un diseno de ejecucion por pasos ("step"): lee un token por llamada y devuelve su nuevo estado, lo que encaja con el ritmo de escritura de un teclado.

La relevancia actual esta en el enfoque multilingue de larga cola (479 idiomas, muchos de ellos de bajos recursos) y en la optimizacion para ejecucion local sin GPU, con pesos int8 que ONNX Runtime convierte a fp32 al cargar, manteniendo el mismo ahorro de pulsaciones que el modelo fp32 a una cuarta parte del tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 4 capas causales Gated DeltaNet + 2 capas de atencion (base Dew `dew-1-hybrid`) |
| Parametros totales | Aproximadamente 15M por modelo (un modelo por grupo de escritura/region) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (recomendado) y fp32 |
| Idiomas soportados | 479 idiomas en el repo; 427 servidos por Glide 1.1 en la libreria `yellowmist` |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.int8.onnx`, `model.onnx`), tokenizer BPE en `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo sigue la base YellowMIST Decoder "Dew", una arquitectura hibrida que combina capas causales Gated DeltaNet (un tipo de modelo de espacio de estados con compuertas) con capas de atencion convencionales. La configuracion concreta es de 4 capas Gated DeltaNet y 2 capas de atencion, con unos 15M de parametros por modelo. El diseno de ejecucion es "step": el modelo lee un token por llamada y devuelve su estado actualizado, con `state_inputs` definiendo la forma inicial de cada entrada de estado (ceros, y las entradas de atencion empiezan vacias). Esto permite mantener el estado entre pulsaciones de teclado sin reprocesar todo el contexto.

Cada carpeta regional incluye un `config.json` con `runtime: "step"`, un `calibration.json` con ajustes por idioma (punto de corte de Glide, fallback de lista de palabras y su punto de corte, longitud minima de sugerencia), un `bigram/<label>.tsv.gz` como fallback de lista de palabras y un `tokenizer.json` BPE cuyo primer token es la etiqueta de idioma `<|lang:xxx_Xxxx|>`. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Prediccion de la siguiente palabra o frase para autocompletado de teclado, con aceptacion mediante la tecla Tab.
- Ejecucion en dispositivo (on-device) mediante ONNX Runtime, sin dependencia de servidor.
- Inferencia por pasos con estado persistente entre pulsaciones, adecuada para escritura interactiva.
- Cobertura multilingue de 479 idiomas en el repo, con 427 servidos por la version 1.1.
- Ajuste por idioma mediante `calibration.json`: punto de corte, fallback de lista de palabras y longitud minima de sugerencia.
- Fallback de lista de palabras por bigramas (`bigram/<label>.tsv.gz`) cuando el modelo no supera el umbral.
- Etiquetado de idioma explicito mediante el primer token del tokenizer (`<|lang:xxx_Xxxx|>`).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Teclados moviles multilingues: el modelo predice la siguiente palabra mientras el usuario escribe y permite aceptar la sugerencia con Tab, reduciendo pulsaciones en idiomas de la larga cola (por ejemplo, `hau_Latn`, `som_Latn`, `ceb_Latn`) que los teclados comerciales suelen cubrir mal.
- Autocompletado en aplicaciones de escritorio y editores de texto: la ejecucion por pasos con estado persistente encaja con un ciclo de tecleo interactivo y evita reprocesar el contexto en cada pulsacion.
- Sistemas con requisitos de privacidad: al ejecutarse en dispositivo con ONNX Runtime, el texto del usuario no sale del terminal, lo que resulta adecuado para entornos regulados.
- Dispositivos de bajos recursos: los pesos int8 (una cuarta parte del tamano del fp32, con el mismo ahorro de pulsaciones segun la model card) permiten desplegar en moviles y equipos sin GPU dedicada.
- Localizacion de productos para mercados regionales: la estructura de carpetas por grupo (`WA`, `ESA`, `AMR`, `AP`, `EU`, `AR`, `INN`, `INS`, `CY`, `ET`, `OA`, `SEA`) permite empaquetar solo los modelos de las regiones relevantes.
- Investigacion en prediccion de texto multilingue de bajos recursos: el benchmark YellowMIST-Bench (next track) y las metricas por idioma facilitan comparar el ahorro de pulsaciones y la tasa de acierto entre versiones.
- Integracion en pipelines de accesibilidad: sugerencias de frase que reducen el esfuerzo motor al escribir, con umbrales configurables por idioma para controlar la tasa de acierto.

## Benchmarks y rendimiento

La model card publica resultados de YellowMIST-Bench (next track) sobre texto tecleado, midiendo el porcentaje de pulsaciones ahorradas con Tab y el porcentaje de sugerencias correctas, con ajustes calibrados en texto reservado que el benchmark no usa (se maximiza el ahorro manteniendo al menos un 50% de sugerencias correctas). Se muestran extractos representativos:

| Idioma | Ahorro 1.1 | Acierto | Ahorro 1.0 | Version servida |
|---|---|---|---|---|
| `eng_Latn` | 40.3% | 54.6% | 34.0% | 1.1 |
| `uzn_Latn` | 33.5% | 45.8% | 22.8% | 1.1 |
| `nrm_Latn` | 27.8% | 50.7% | 26.0% | 1.1 |
| `hau_Latn` | 16.6% | 43.6% | 14.5% | 1.1 |
| `lin_Latn` | 14.5% | 55.0% | 23.2% | 1.0 |
| `plt_Latn` | 14.0% | 53.7% | 12.2% | 1.1 |
| `kin_Latn` | 13.6% | 51.7% | 13.4% | 1.1 |
| `pap_Latn` | 13.1% | 52.6% | 10.3% | 1.1 |
| `ban_Latn` | 12.1% | 56.0% | 12.1% | 1.1 |
| `ceb_Latn` | 11.8% | 62.0% | 11.3% | 1.1 |
| `som_Latn` | 11.3% | 51.2% | 10.7% | 1.1 |
| `rhg_Latn` | 66.1% | 67.5% | 66.8% | 1.0 |

La model card indica que, sobre 24 idiomas, el cambio mediano de ahorro de pulsaciones entre el modelo int8 y el fp32 es de 0.0 puntos. Los resultados completos por idioma estan en la model card del repositorio. No se han publicado resultados de benchmarks de conocimiento general (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo no esta orientado a esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; con aproximadamente 15M de parametros por modelo, el peso en fp32 ronda los 60 MB y en int8 unos 15 MB por modelo, aunque el repo completo ocupa 2.4 GB por incluir los 12 grupos regionales.
- GPU recomendadas: no requiere GPU; el despliegue objetivo es CPU en dispositivo mediante ONNX Runtime.
- Cabe en cualquier GPU de consumo e incluso en moviles y sistemas embebidos; no necesita A100, H100 ni RTX 4090.
- Opciones de despliegue: ONNX Runtime a traves de la libreria `yellowmist` (Python y JavaScript), que gestiona el modelo por pasos, mantiene el estado entre pulsaciones y aplica los ajustes por idioma.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el diseno por pasos busca minimizar el coste por pulsacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YellowMIST Glide 1.1 | ~15M por modelo regional | No disponible | Prediccion de siguiente palabra on-device, 479 idiomas | Apache 2.0 | Hugging Face (ONNX) |
| YellowMIST Glide 1.0 | ~15M por modelo regional | No disponible | Version anterior, retenida para 48 idiomas | No disponible | Hugging Face |
| Alternativas comerciales de teclado (Gboard, SwiftKey) | No disponible | No disponible | Autocompletado integrado en teclado | Propietaria | Solo como producto |

No se dispone de datos publicos de modelos comparables de codigo abierto con el mismo enfoque multilingue on-device en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado en prediccion de siguiente palabra: no es un modelo de proposito general y no debe usarse para generacion libre, razonamiento o codigo.
- 48 idiomas permanecen en Glide 1.0 porque la version 1.1 ahorra menos pulsaciones en el benchmark; el comportamiento varia notablemente por idioma (desde 0.9% en `fuv_Latn` hasta 66.1% en `rhg_Latn`).
- La tasa de acierto de sugerencias se calibra para mantenerse en torno o por encima del 50%; por debajo de ese umbral el fallback de bigramas sustituye al modelo.
- No se documentan sesgos conocidos ni evaluaciones de robustez; al entrenarse sobre texto de 479 idiomas, la calidad depende fuertemente de la disponibilidad de datos por idioma.
- Riesgo de alucinacion: no aplica en el sentido habitual, pero las sugerencias pueden ser incorrectas o inapropiadas en contextos sensibles; el umbral de calibracion y el fallback mitigan parte del riesgo.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los datos de entrenamiento, no detalladas en la model card.
- El repo completo ocupa 2.4 GB; en produccion conviene empaquetar solo los grupos regionales necesarios.
- No se especifican la longitud de contexto ni los detalles de entrenamiento, lo que limita la evaluacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/olaverse/YellowMIST-Glide-1.1
- Repositorio Dew: https://github.com/Olaverse-Labs/dew
