# STPWB/NemoChonk-Nano-95B-Heretic-MTP-RP-zh-Basalt

## Resumen

NemoChonk-Nano-95B-Heretic-MTP-RP-zh-Basalt es un bloque MTP (multi-token prediction, tambien llamado "drafter") reentrenado para Mistral 5 Nano de 95B parametros (variante Heretic). Lo publica el usuario STPWB en Hugging Face y no es un modelo independiente: es un componente de decodificacion especulativa que predice los siguientes tokens para que el modelo grande solo tenga que verificarlos. El entrenamiento se hizo sobre texto generado por el propio modelo, mayoritariamente roleplay y ficcion en chino con razonamiento extenso.

Su relevancia es de nicho pero tecnica: no modifica las salidas del modelo (el modelo principal verifica y descarta los tokens incorrectos), y los datos del autor muestran que la ganancia real depende del motor. Con Basalt 0.11.0 oficial y una GPU de 12 GB el rendimiento es practicamente identico al drafter propio (98 frente a 100 tok/s), mientras que con el motor parcheado que incluye el repositorio sube de 173 a 185 tok/s en general y de 169 a 197 tok/s en roleplay.

El repositorio es ligero (0,2 GB) porque solo contiene el bloque drafter, vocabulario y scripts de instalacion, no los pesos del modelo completo. El modelo base declarado es `synthetic0x/NemoChonk-Nano-95B-A7B-Heretic`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bloque MTP (drafter de decodificacion especulativa) para un transformer MoE; el modelo base es Mistral 5 Nano, MoE con aproximadamente 7B parametros activos (segun el nombre del modelo base) |
| Parametros totales | No disponible para el drafter; el modelo base se denomina 95B (95 mil millones) |
| Parametros activos | Aproximadamente 7B en el modelo base (etiqueta A7B); no disponible para el drafter |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para el drafter; el pack Basalt probado se denomina MXFP4 |
| Idiomas soportados | Chino (`zh`), ingles (`en`) y japones (`ja`) |
| Licencia | `mistral-5-ecosystem-open-weight-license` (campo `license: other` en el YAML); el parche del motor incluido es MIT |
| Formato de pesos | Pack propietario de Basalt (`.basalt`) mas archivos auxiliares (`draft_vocab.txt`, `install_drafter.py`); el repo pesa 0,2 GB |

## Arquitectura y entrenamiento

El componente es el bloque MTP que Mistral 5 Nano incorpora de serie, reentrenado por el autor sobre texto autogenerado por el propio modelo, con predominio de roleplay y ficcion en chino y razonamiento largo. El drafter no altera la distribucion del modelo grande: genera hipotesis de los dos o tres tokens siguientes y el modelo completo las verifica y descarta las incorrectas, de modo que la calidad de la generacion no cambia.

La aportacion tecnica es el motor parcheado incluido en `engine/basalt-nano19.patch` (licencia MIT), construido sobre Basalt en el commit `b6b0120405b149ea784cc65f8dccaf2672e63499`. Anade cargas de matrices densas en 6 bits (`NANO_DENSE`), uso de una GPU AMD Radeon con Vulkan 1.3 como segunda tarjeta para computar expertos (`NANO_SIDE`), carga del drafter desde archivo independiente sin tocar el pack (`NANO_DRAFT_FILE`), un umbral de confianza para el tercer token especulado (`NANO_DRAFT_LATER=0.7`) y agrupacion de cuatro pasos pequenos por lanzamiento (`NANO_TAIL=3`). Incorpora dos pull requests publicos a Basalt: arena unica para pesos densos (Robert Wasilewski) y heat de expertos con decaimiento exponencial (M4trixm4n). El parche se compilo unicamente en Windows 11 con MSVC 14.44 y CUDA 13.0 para RTX 50.

## Capacidades

- Aceleracion de inferencia mediante decodificacion especulativa para Mistral 5 Nano 95B (variante Heretic).
- Prediccion multi-token de hasta tres token por paso cuando el motor decide especular en profundidad.
- Sesgo explicito hacia chino: acierto del primer token del 57% frente al 46% del drafter original.
- Rendimiento aceptable en japones (56% en el primer token, equilibrado con el drafter original).
- Instalacion reversible mediante `install_drafter.py` y opcion `--undo` que restaura el pack bit a bit.
- Uso defensivo con el pack `L3Digital/NemoChonk-Nano-95B-A7B-Heretic-Basalt` (59 GB); el script verifica todos los tensores antes de aplicar cambios.
- No anade generacion de texto, vision, audio, tool calling ni razonamiento propio: es exclusivamente un componente de aceleracion.

## Casos de uso

- Servir roleplay y ficcion en chino con mayor throughput: con el motor parcheado el autor mide 169 a 197 tok/s en roleplay, frente a 169 tok/s con el drafter original, siendo el chino el dominio objetivo del reentrenamiento.
- Escritura de historias largas con modo pensamiento en produccion: la prediccion de segundo y tercer token tiene tasas del 58% y 61% cuando las anteriores son correctas, lo que reduce el numero de pasos verificados en generaciones de 1.600 tokens con `max` thinking.
- Despliegue en equipos con GPU pequena y expertos en RAM: util para determinarse empíricamente si compensa; el autor advierte que con solo 12 GB de VRAM el coste de verificar (3 a 5 ms) limita la especulacion a un token.
- Evaluacion de infraestructura dual GPU NVIDIA y AMD: el parche permite descargar expertos en una RX 6750 XT por Vulkan mientras la GPU NVIDIA lleva el modelo denso, escenario medido de 100 a 173 tok/s.
- Investigacion sobre decodificacion especulativa dependiente del dominio: las tablas por idioma y categoria (roleplay, historias, hechos, codigo, japones, ingles) sirven para reproducir experimentos de acierto de drafter.
- Integracion en pipelines Basalt existentes: requiere detener Basalt, ejecutar el script (unos 10 segundos en NVMe) y arrancar con `--draft-vocab nano-drafter/draft_vocab.txt`, sin cambios en el motor.

## Benchmarks y rendimiento

Acierto del drafter sobre 119 conversaciones fuera del entrenamiento:

| Metrica | Drafter propio | Este drafter |
|---|---|---|
| Primer token | 56% | 59% |
| Segundo token (si el primero fue correcto) | 39% | 58% |
| Tercer token (si el segundo fue correcto) | 29% | 61% |
| Primer token, chino | 46% | 57% |
| Primer token, japones | 54% | 56% |
| Primer token, codigo | 67% | 63% |
| Primer token, ingles | 62% | 55% |

Throughput en RTX 5070 12 GB, Ryzen 9 7950X, 96 GB DDR5-5400, Windows 11, 24 preguntas con temperatura 1 y hasta 1.600 tokens:

| Escenario (tok/s) | Oficial 0.11.0, propio | Oficial 0.11.0, este | Parcheado, propio | Parcheado, este |
|---|---|---|---|---|
| Todas (24) | 100 | 98 | 173 | 185 |
| Roleplay (2) | 99 | 107 | 169 | 197 |
| Historias (4) | 99 | 101 | 163 | 188 |
| Hechos (6) | 98 | 94 | 163 | 176 |
| Codigo (7) | 101 | 98 | 186 | 190 |
| Japones (2) | 115 | 106 | 190 | 202 |
| Ingles (3) | 96 | 98 | 176 | 173 |

Sin la segunda GPU (solo RTX 5070, motor parcheado, una ronda): 112 a 119 tok/s global, historias 113 a 134, roleplay 121 a 134, codigo 106 a 109, ingles 105 a 101. Las cifras parcheadas del primer cuadro usan un RX 6750 XT adicional y matrices densas en 6 bits; la mejora de 100 a 173 tok/s corresponde al motor, no al drafter.

## Requisitos de hardware

- Requiere el modelo completo: pack Basalt de Mistral 5 Nano 95B de 59 GB mas este drafter de 0,2 GB.
- Medido por el autor en una RTX 5070 de 12 GB con 96 GB de RAM DDR5-5400: con expertos en RAM el drafter aporta poco o nada (98 frente a 100 tok/s).
- Segunda GPU soportada solo AMD Radeon con Vulkan 1.3, probada con RX 6750 XT.
- Configuracion medida con dos GPU: RTX 5070 y RX 6750 XT, matrices densas en 6 bits, 173 a 185 tok/s con el motor parcheado.
- El autor no ha podido medir escenarios con suficiente VRAM para mantener los expertos en tarjeta, donde deberia compensar la especulacion multistep.
- Despliegue: Basalt 0.11.0 oficial o el motor parcheado incluido en `engine/`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Compilacion del parche solo probada en Windows 11 con MSVC 14.44 y CUDA 13.0; hay build listo en `STPWB/Mistral-5-Nano-Dual-GPU-NVIDIA-AMD-Basalt`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este drafter | No disponible (repo 0,2 GB) | No disponible | 185 tok/s global, 197 roleplay (motor parcheado) | `mistral-5-ecosystem-open-weight-license` | Hugging Face, 0 descargas |
| Drafter propio de Mistral 5 Nano | No disponible | No disponible | 173 tok/s global, 169 roleplay (motor parcheado) | Incluida en el modelo base | Incluida en el pack |
| `synthetic0/NemoChonk-Nano-95B-A7B-Heretic` | 95B (7B activos) | No disponible | Modelo base; no es un drafter | No disponible | Hugging Face |
| Otros drafters para Mistral 5 Nano | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Dominio restringido: entrenado para chino (roleplay y ficcion). En ingles y codigo el acierto del primer token es inferior al del drafter original (55% frente a 62% en ingles, 63% frente a 67% en codigo).
- Sin ganancia practica con Basalt 0.11.0 oficial y GPU de 12 GB: 98 frente a 100 tok/s; el autor lo declara explicitamente.
- Solo probado con el pack `L3Digital/NemoChonk-Nano-95B-A7B-Heretic-Basalt`; packs de Mistral 5 Nano original u otras versiones no se han probado.
- El script de instalacion modifica unos 81 MB del pack; tras instalar, el archivo deja de coincidir con el checksum de descarga. No borrar el archivo `.basalt.own-drafter`, necesario para revertir.
- El motor parcheado es un experimento sin soporte para un PC concreto, compilado solo en Windows 11 con CUDA 13.0 y MSVC 14.44.
- La opcion `NANO_DENSE` cambia ligeramente el modelo (matrices densas en 6 bits en lugar de 8).
- No hay datos de calidad de generacion propios del drafter: solo tasa de acierto de token y throughput.
- Licencia `mistral-5-ecosystem-open-weight-license`: revisar sus condiciones antes de uso comercial.
- Riesgo de sesgo y alucinacion no evaluado en la documentacion; al ser un drafter verificado por el modelo principal, no introduce alucinaciones directamente, pero el modelo base conserva sus riesgos.
- Sin descargas ni likes en el momento de la ficha: validacion comunitaria nula.
- El autor pide en la pestana Community datos de usuarios con GPU grande; no existen mediciones de ese escenario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/STPWB/NemoChonk-Nano-95B-Heretic-MTP-RP-zh-Basalt
- Modelo base: https://huggingface.co/synthetic0/NemoChonk-Nano-95B-A7B-Heretic
- Pack Basalt de referencia: https://huggingface.co/L3Digital/NemoChonk-Nano-95B-A7B-Heretic-Basalt
- Build de motor dual GPU: https://huggingface.co/STPWB/Mistral-5-Nano-Dual-GPU-NVIDIA-AMD-Basalt
- Repositorio Basalt: https://github.com/jesdga95/basalt
