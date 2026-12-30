# Sachin0496as/vehiclegpt-tinyasr-fixed300

## Resumen

VehicleGPT TinyASR (`tinyasr_hi_fixed300.tzf`) es un checkpoint de reconocimiento automatico del habla (ASR) desarrollado por Sachin0496as para el backend opcional `tinyasr` / `tinyasr-deva` del sistema `vehiclegpt-r2` (`vehicle-finals`). Su propósito es ofrecer transcripcion offline de voz en entornos de automocion, con enfasis en habla Hinglish (mezcla hindi-ingles) y en condiciones acusticas de cabina de vehiculo (ruido de ventilador, motor, etc.).

El modelo se distribuye como un bundle binario con huella SHA-256 fijada, junto a una biblioteca nativa (`libtinyasr-linux-x86_64.so`) y un detector de actividad de voz Silero VAD en formato ONNX. El autor lo identifica explicitamente como experimental y solo apto para revision: todas las transcripciones requieren revision humana (`needs_confirmation=True`) y el checkpoint no alcanza todavia el objetivo de WER inferior al 5 % en habla con code-switching MUCS ni en Hindi Monsoon.

Es relevante ahora porque documenta metricas reproducibles (WER por split y condicion, con controles en blanco 20/20) sobre un modelo de ASR de bajo consumo (~195 MiB de RSS standalone en 2 nucleos de CPU), orientado a despliegue embebido sin conexion en vehiculos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hi, en (incluye Hinglish y salida en escritura latina y devanagari) |
| Licencia | Apache-2.0 |
| Formato de pesos | `tinyasr_hi_fixed300.tzf` (bundle propietario del runtime `tinyasr`); Silero VAD en ONNX |

## Arquitectura y entrenamiento

No se han publicado detalles de arquitectura, numero de parametros ni proceso de entrenamiento en la informacion disponible. La model card solo describe el artefacto como un paquete de release con checksum fijado para el backend `tinyasr` / `tinyasr-deva` de `vehiclegpt-r2`, acompanado de `libtinyasr-linux-x86_64.so` y `silero_vad.onnx`.

Los unicos datos tecnicos reproducibles son las condiciones de evaluacion: 2 nucleos de CPU fijados, ~195 MiB de RSS standalone y 20 controles en blanco superados. Se aplican opciones de procesado como `hpf80`, `pad250` y sesgo de contexto (`ctx_score=1.5` para Hinglish, `ctx_score=0.0` para splits en devanagari). No se especifica dataset de entrenamiento, numero de tokens ni uso de RLHF/DPO.

## Capacidades

- Reconocimiento automatico del habla offline en hindi, ingles y Hinglish (code-switching).
- Salida en escritura latina (`hi`) y en devanagari (`hi-Deva`).
- Deteccion de actividad de voz mediante Silero VAD (`silero_vad.onnx`) para segmentar audio antes de la transcripcion.
- Sesgo opcional con glosario generico de automocion (`ctx_score`) en modo Hinglish.
- Orientado a escenarios de cabina con ruido (ventilador `fan10`, motor `car0`).
- Marcado obligatorio de revision humana (`needs_confirmation=True`) en todas las transcripciones.

## Casos de uso

- Consulta de voz en cabina para control de sistemas del vehiculo: transcripcion offline de ordenes en hindi e ingles con Silero VAD, adecuada para entornos sin conectividad.
- Dictado rapido en automocion con revision humana: el flag `needs_confirmation=True` obliga a confirmar cada transcripcion, apropiado para flujos donde el error tiene consecuencias.
- Evaluacion interna de ASR embebido: las tablas de WER por split (`drive_hi`, `drive_mix`, `monsoon_hi`, `mucs_*`) permiten comparar cambios de configuracion (`hpf80`, `pad250`, `ctx_score`) frente a un baseline reproducible.
- Prototipado de interfaces Hinglish: el modo `hi` con `ctx_score=1.5` y glosario de automocion ofrece WER de 10,69–20,55 % en los splits `drive_*` y `replay`, util para prototipos acotados.
- Investigacion sobre code-switching: los splits `mucs_drive` y `mucs_confirm` documentan el rendimiento en habla code-switched (41–49 % en `hi`, 54–62 % en `hi-Deva`), sirviendo de referencia negativa para mejorar modelos.
- Integracion en pipelines Linux x86_64: la biblioteca `libtinyasr-linux-x86_64.so` y el bundle `.tzf` con SHA-256 permiten despliegue reproducible en equipos de borde con pocos recursos (~195 MiB de RSS).

## Benchmarks y rendimiento

Resultados verificados en 2 nucleos de CPU fijados, ~195 MiB de RSS standalone y 20/20 controles en blanco. La tabla muestra el WER con recuento de errores/total:

| Split / Condicion | `hi` raw | `hi` + hpf80 + pad250 + ctx1.5 | `hi-Deva` raw | `hi-Deva` + hpf80 + pad250 + ctx1.5 |
|---|---:|---:|---:|---:|
| `replay` / `fan10` | 14,09 % (105/745) | 16,11 % (120/745) | 11,41 % (85/745) | 12,48 % (93/745) |
| `drive_hi` / `fan10` | 10,69 % (34/318) | 12,58 % (40/318) | 8,18 % (26/318) | 9,43 % (30/318) |
| `drive_hi` / `car0` | 11,01 % (35/318) | 12,58 % (40/318) | 7,86 % (25/318) | 8,49 % (27/318) |
| `drive_mix` / `fan10` | 20,55 % (67/326) | 17,18 % (56/326) | 25,77 % (84/326) | 25,46 % (83/326) |
| `drive_mix` / `car0` | 19,63 % (64/326) | 16,56 % (54/326) | 25,46 % (83/326) | 24,85 % (81/326) |
| `monsoon_hi` / `fan10` | 19,71 % (124/629) | 16,69 % (105/629) | 14,31 % (90/629) | 17,65 % (111/629) |
| `monsoon_hi` / `car0` | 14,94 % (94/629) | 12,88 % (81/629) | 11,13 % (70/629) | 13,04 % (82/629) |
| `mucs_drive` / `fan10` | 48,61 % (350/720) | 45,56 % (328/720) | 60,69 % (437/720) | 63,61 % (458/720) |
| `mucs_drive` / `car0` | 47,50 % (342/720) | 43,89 % (316/720) | 62,22 % (448/720) | 62,64 % (451/720) |
| `mucs_confirm` / `fan10` | 43,07 % (314/729) | 40,47 % (295/729) | 54,32 % (396/729) | 57,34 % (418/729) |
| `mucs_confirm` / `car0` | 41,02 % (299/729) | 43,07 % (314/729) | 55,01 % (401/729) | 57,48 % (419/729) |

En `hi` el sesgo de contexto (`ctx_score=1.5`) mejora `drive_mix` (20,55 % a 17,18 % en `fan10`; 19,63 % a 16,56 % en `car0`) y `mucs_drive` en `fan10` (48,61 % a 45,56 %), pero empeora `replay` y `drive_hi`. En `hi-Deva` el autor indica que el contexto se desactiva (`ctx_score=0.0`) porque perjudica los splits en devanagari.

## Requisitos de hardware

- Huella de recursos declarada: ~195 MiB de RSS standalone en 2 nucleos de CPU.
- Bundle principal: 42.916.681 bytes (~41 MiB); biblioteca nativa: 1.652.808 bytes; Silero VAD: 2.204.103 bytes.
- GPU recomendadas: no disponible (la evaluacion publicada es en CPU).
- Cabe en cualquier equipo Linux x86_64 (incluidos portatiles y sistemas embebidos); requisitos de GPU no disponibles.
- Despliegue: biblioteca `libtinyasr-linux-x86_64.so` junto al bundle `.tzf`; integracion prevista en `vehiclegpt-r2` / `vehicle-finals`. No se documenta soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. Solo se indica el entorno de evaluacion (2 nucleos de CPU, ~195 MiB de RSS).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VehicleGPT TinyASR | no disponible | no disponible | 7,86–63,61 % segun split y condicion | Apache-2.0 | Bundle en Hugging Face |
| Alternativas en la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en el material proporcionado.

## Limitaciones y advertencias

- Estado experimental: el autor la califica como "parked-review only" y todas las transcripciones requieren revision humana (`needs_confirmation=True`).
- No cumple el objetivo de WER inferior al 5 %: los mejores resultados son 7,86 % (`drive_hi` / `fan10` en `hi-Deva`) y el resto supera holgadamente ese umbral.
- Mal rendimiento en code-switching: `mucs_drive` y `mucs_confirm` alcanzan entre 40,47 % y 63,61 % de WER.
- El sesgo de contexto (`ctx_score=1.5`) no es uniformemente beneficioso: empeora `replay`, `drive_hi` y los splits en devanagari; para estos ultimos debe usarse `ctx_score=0.0`.
- Dependencia de plataforma: la biblioteca nativa publicada es `linux-x86_64`; no se documentan builds para Linux ARM, macOS ni Windows.
- Formato de pesos propietario (`.tzf`), lo que limita la portabilidad a otros runtimes.
- La unica libreria externa es Silero VAD, bajo licencia MIT (distinta de la Apache-2.0 del bundle); revisar `NOTICE` para atribuciones.
- La model card no documenta el dataset de entrenamiento ni evaluaciones fuera de los splits citados, lo que impide generalizar el rendimiento a otros dominios.
- No se ha publicado informacion sobre sesgos demograficos, linguisticos o dialectales; usese con cautela en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Sachin0496as/vehiclegpt-tinyasr-fixed300
- Otros enlaces relevantes: no disponible (la model card no incluye papers, repositorios, blogs ni demos adicionales).
