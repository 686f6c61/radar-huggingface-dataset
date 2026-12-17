# pawelklimkowski/smol-garden

## Resumen

Smol Garden es un repositorio de dos modelos generativos pequenos, Hanami (213.981 parametros) y Garden 02 (284.520 parametros), desarrollados por Pawel Klimkowski. Su proposito es la generacion procedural de flores en 3D a partir de una semilla numerica: ambos modelos construyen la misma flor sobre un mismo tallo, pero con conjuntos de piezas distintos (111 piezas para Hanami y 173 para Garden 02). No es un modelo de lenguaje: se trata de modelos de ensamblaje personalizados que combinan pesos aprendidos con geometria de piezas, reglas de conexion y comprobaciones de inventario.

La relevancia de Smol Garden reside en su escala extrema (menos de 300.000 parametros) y en su enfoque de inferencia completamente local en CPU mediante Node.js 22 o superior, sin necesidad de GPU. El proyecto se apoya en el ecosistema LDraw y en el aviso de BrickNet, lo que sugiere un dominio de piezas tipo construccion modular. Los pesos se distribuyen en formato SafeTensors y el repositorio ocupa 0,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de ensamblaje procedural personalizado (no es un transformer de lenguaje) |
| Parametros totales | Hanami: 213.981; Garden 02: 284.520 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en SafeTensors; inferencia en CPU via Node.js) |
| Idiomas soportados | en |
| Licencia | no disponible (el repositorio incluye ficheros de creditos y avisos de LDraw y BrickNet) |
| Formato de pesos | SafeTensors (hanami/model.safetensors y garden-02/model.safetensors) |

## Arquitectura y entrenamiento

La model card describe Smol Garden como dos modelos de ensamblaje personalizados ("custom assembly models"). Hanami construye el tallo, las ramas y las flores a partir de una caja de piezas; Garden 02 conserva el tallo generado por Hanami y cultiva nuevas cabezas de flor a partir de una bandeja mas grande. El generador incluido combina los pesos aprendidos con geometria de piezas, reglas de conexion y comprobaciones de inventario.

No se proporcionan datos sobre la arquitectura interna (tipo de red, capas, mecanismo de atencion), el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La unica informacion tecnica disponible es el numero de parametros de cada modelo y el hecho de que la inferencia se ejecuta localmente en CPU con Node.js 22 o superior, a partir de una semilla entera en el rango 0 a 4294967295. La salida es un fichero JSON con la semilla y dos arrays de piezas (`hanami` y `garden02`), donde cada pieza registra numero de parte, color, posicion, orientacion y conexiones.

## Capacidades

- Generacion procedural de flores 3D a partir de una semilla numerica entera (0 a 4294967295).
- Generacion de dos variantes sobre el mismo tallo: Hanami (111 piezas) y Garden 02 (173 piezas).
- Salida estructurada en JSON con metadatos por pieza: numero de parte, color, posicion, orientacion y conexiones.
- Aplicacion de reglas de conexion y comprobaciones de inventario durante la generacion.
- Inferencia local en CPU sin GPU, mediante Node.js 22 o superior.
- Reproducibilidad determinista a partir de la semilla.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni soporte de agentes.

## Casos de uso

- Generacion de arte procedural y diseno generativo: el modelo produce composiciones florales 3D reproducibles a partir de una semilla, util para explorar variaciones de diseno de forma determinista y sin coste de GPU.
- Prototipado de piezas de construccion modular: al registrar numero de parte, color, posicion, orientacion y conexiones, la salida JSON puede alimentar herramientas de visualizacion o de ensamblaje tipo LDraw.
- Demostraciones educativas de modelos generativos: con menos de 300.000 parametros y ejecucion en CPU, sirve para explicar generacion procedural y ensamblaje basado en reglas en entornos docentes.
- Comparacion de variantes generativas: la funcionalidad de comparar la misma semilla entre Hanami y Garden 02 permite estudiar como cambia el resultado al ampliar la bandeja de piezas (de 111 a 173).
- Integracion en pipelines de diseno generativo offline: el comando `node generate.mjs <seed>` produce un JSON consumible por scripts posteriores sin dependencias de red.
- Generacion de catalogos de variaciones: iterando semillas se obtienen conjuntos de flores distintas para catalogos, fondos o assets de experimentacion digital.
- Validacion de reglas de ensamblaje: las comprobaciones de inventario y conexiones del generador permiten probar restricciones de piezas en un entorno controlado antes de llevar los disenos a un dominio fisico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; la inferencia se ejecuta en CPU.
- GPU recomendadas: no disponible; el proyecto no requiere GPU.
- Cabe en consumer GPU: no aplica (ejecucion en CPU).
- Opciones de despliegue: Node.js 22 o superior con el generador incluido (`node generate.mjs <seed>`); descarga del repositorio con la CLI de Hugging Face (`hf download pawelklimkowski/smol-garden --local-dir smol-garden`).
- Latencia y throughput estimados: no disponible.
- Espacio en disco: el repositorio ocupa 0,0 GB segun los metadatos de Hugging Face.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de generacion procedural de flores 3D con ensamblaje de piezas y esta escala de parametros.

## Limitaciones y advertencias

- Los resultados son experimentos digitales: la model card indica explicitamente que la estabilidad fisica, la disponibilidad de piezas y cada union quedan sin verificar.
- Garden 02 depende del tallo generado por Hanami; no funciona de forma independiente.
- Licencia no disponible en los metadatos de Hugging Face; el repositorio incluye ficheros de creditos de piezas y diseno, terminos de LDraw y aviso de BrickNet que deben revisarse antes de cualquier uso.
- LEGO es una marca registrada del LEGO Group, que no patrocina ni respalda el proyecto.
- El modelo solo soporta ingles como idioma declarado y no tiene capacidades de lenguaje natural.
- Al ser modelos de ensamblaje personalizados, no son compatibles con pipelines estandar de transformers, vLLM, llama.cpp ni Ollama.
- Riesgo de alucinacion en el sentido de piezas o conexiones no validas: el generador aplica comprobaciones de inventario, pero la model card no garantiza que todas las combinaciones sean fisicamente construibles.
- Sesgos conocidos: no disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pawelklimkowski/smol-garden
- Demo en Spaces: https://huggingface.co/spaces/pawelklimkowski/smol-garden
- Sitio del proyecto: https://smol.garden/#about
- Comparacion con la misma semilla: https://smol.garden/compare/?seed=745539704
- Animacion de piezas: https://smol.garden/#bloom
- Ejemplo Hanami: https://smol.garden/?seed=745539704&model=hanami#flowers
- Ejemplo Garden 02: https://smol.garden/?seed=745539704&model=garden02#flowers
- Pesos Hanami: https://huggingface.co/pawelklimkowski/smol-garden/resolve/main/hanami/model.safetensors?download=true
- Pesos Garden 02: https://huggingface.co/pawelklimkowski/smol-garden/resolve/main/garden-02/model.safetensors?download=true
- Config Hanami: ./hanami/config.json
- Config Garden 02: ./garden-02/config.json
- Creditos de piezas y diseno: ./licenses/garden-credits.txt
- Terminos de LDraw: ./licenses/CAreadme.txt
- Aviso de BrickNet: ./licenses/bricknet.txt
