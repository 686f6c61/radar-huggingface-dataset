# WonseokJayJung/ZERA-Music-Global-v1

## Resumen

ZERA Music Global v1 es una flota de adaptadores LoKr (LyCORIS) de bajo rango para síntesis de musica texto-a-musica en estereo a 48 kHz, desarrollada por CONNECT AI LAB (usuario WonseokJayJung) sobre el modelo base ACE-Step 1.5 Turbo, de licencia MIT. El problema que aborda es la personalizacion estilistica ligera y portable: en lugar de reentrenar el backbone, publica siete cartuchos independientes de 1,83 a 3,54 MB cada uno (unos 14 MB en total) que modifican el timbre del DiT de flow matching con solo el 0,01-0,02 % de los parametros entrenables.

Su relevancia actual radica en dos aportaciones tecnicas documentadas por el autor: la demostracion causal de que las proyecciones de valor y salida (`v_proj`, `o_proj`) concentran la sensibilidad de timbre del modelo (16 de 16 modulos mas sensibles, con `decoder.layers.0.self_attn.v_proj` como maximo), y la fusion aditiva Kronecker en tiempo cero (`W = W_0 + 0.45 ΔW_A + 0.45 ΔW_B`) que combina dos cartuchos sin pasos adicionales de entrenamiento. La inferencia se acelera de forma nativa en Apple Silicon mediante MLX (hasta 9,0 veces mas rapido que tiempo real, RTF de 0,111-0,184) y soporta cuatro idiomas: coreano, ingles, japones y espanol.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoKr (LyCORIS) sobre un backbone DiT de flow matching (ACE-Step 1.5 Turbo) |
| Parametros totales | 270.336 parametros entrenables en los cartuchos VO-Only (0,01 % del backbone) y 540.672 en los cartuchos QKVO (0,02 %); el tamano del backbone ACE-Step 1.5 no esta disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los datos se expresan como tamano de cartucho: 1,83 MB y 3,54 MB) |
| Idiomas soportados | Coreano (ko), ingles (en), japones (ja), espanol (es) |
| Licencia | ZERA SF-1.1 (ZERA Solo-Founder & Non-Commercial License 1.1); backbone ACE-Step 1.5 bajo MIT |
| Formato de pesos | Compatible con MLX y LyCORIS (cartuchos LoKr); no se detalla el formato exacto de fichero |

## Arquitectura y entrenamiento

El modelo no es un generador autonomo, sino un conjunto de siete adaptadores de rango bajo del tipo LoKr integrados en las capas de atencion del DiT de flow matching de ACE-Step 1.5 Turbo. Los cartuchos se dividen en dos configuraciones: QKVO, que modifica `q_proj`, `k_proj`, `v_proj` y `o_proj` con 540.672 parametros (1,83 MB, salvo `noir_brut` con 3,54 MB), y VO-Only, que se limita a `v_proj` y `o_proj` con 270.336 parametros (1,83 MB). Segun la model card, el analisis de atribucion por gradientes mostro que 16 de 16 modulos mas sensibles pertenecen a `v_proj` y `o_proj`, sin ningun `q_proj` ni `k_proj` en el top, lo que motivo la variante VO-Only y su comparacion causal con controles QK-Only de identico presupuesto de parametros.

No se detallan en la informacion disponible el numero de tokens de audio empleado, la composicion del dataset de entrenamiento ni el uso de tecnicas como RLHF o DPO, algo esperable en un adaptador de sintesis musical. Las innovaciones declaradas por el autor son el predominio de las proyecciones de valor y salida en el timbre, la superioridad de LoKr de 1,83-3,54 MB frente a un LoRA estandar de 42,05 MB (11,01 millones de parametros) en terminos de coseno de timbre sobre datos no vistos y de estrechez del centroide espectral, y la fusion aditiva de Kronecker en tiempo cero.

## Capacidades

- Generacion de musica texto-a-musica en estereo a 48 kHz.
- Cinco generos globales mediante etiquetas disparadoras: `zera_sound` (cinematografico oscuro, Noir Brut), `zera_seoul` (K-Pop y K-Indie moderno), `zera_tokyo` (lo-fi y city-pop de Shibuya), `zera_latin` (afrobeats latino y guitarra espanola) y `zera_epic` (trailer sinfonico hibrido).
- Multilinguismo de prompt en coreano, ingles, japones y espanol.
- Fusion sonora Kronecker en tiempo cero: combinar dos cartuchos para obtener generos hibridos coherentes sin entrenamiento adicional.
- Inferencia local acelerada en Apple Silicon mediante MLX.
- Ejecucion gratuita en Google Colab con GPU T4, ademas de uso local sin telemetria en la nube.
- No se menciona soporte de tool calling, function calling, razonamiento multi-paso, agentes, vision ni audio de entrada.

## Casos de uso

- Produccion musical independiente: generar pistas de 48 kHz estereo con un estilo especifico cargando el cartucho correspondiente (por ejemplo, `zera_tokyo` para city-pop), aprovechando el bajo consumo de memoria de adaptadores de 1,83 MB.
- Prototipado rapido de bandas sonoras: usar `zera_epic` para bocetos de trailer sinfonico antes de la orquestacion final, con RTF de 0,111-0,184 en Apple Silicon.
- Diseno de generos hibridos: combinar dos cartuchos mediante `lycoris_net.merge_to()` para explorar fusionees como jazz oscuro de Shibuya o pop global Seul-Madrid sin reentrenar.
- Aplicaciones en el mercado coreano y japones: generar bases de K-Pop con `zera_seoul` o lo-fi japones con `zera_tokyo_lofi_vo`, aprovechando el soporte nativo de prompt en ko y ja.
- Contenido en espanol: producir afrobeats latinos o guitarras espanolas con `zera_latin`, dirigido a creadores hispanohablantes que necesitan respuestas a prompts en es.
- Experimentacion academica en Apple Silicon: investigar adaptacion de bajo rango y fusion Kronecker de adaptadores sobre un DiT de flow matching con MLX, con una huella de 14 MB en disco.
- Educacion y demos en navegador: ejecutar los cuadernos de Colab en GPU T4 para demostrar generacion musical sin infraestructura propia.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (coseno de marca `BrandCos` y error de centroide espectral `CentErr`):

| Cartucho | Configuracion | Parametros | Tamano | Resultado verificado |
|---|---|---:|---:|---|
| `noir_brut` | q,k,v,o_proj | 540.672 | 3,54 MB | BrandCos 0,9931 (frente a 0,9880 de LoRA 42 MB y 0,9826 de base) |
| `noir_vo_lokr` | v_proj, o_proj | 270.336 | 1,83 MB | Centroide mas estrecho: 547,6 Hz; +0,0116 Cos y -201 Hz frente al control QK-Only |
| `seoul_pop` | q,k,v,o_proj | 540.672 | 1,83 MB | CentErr -73,8 % (de 1253,5 a 327,8 Hz) |
| `tokyo_lofi_vo` | v_proj, o_proj | 270.336 | 1,83 MB | BrandCos 0,9871 frente a 0,9825 de QKVO completo; CentErr 600,4 frente a 681,0 Hz |
| `tokyo_lofi` | q,k,v,o_proj | 540.672 | 1,83 MB | BrandCos 0,9825; CentErr -50,1 % |
| `latin_pulse` | q,k,v,o_proj | 540.672 | 1,83 MB | CentErr -42,0 % (de 284,3 a 164,9 Hz) |
| `orchestral_epic` | q,k,v,o_proj | 540.672 | 1,83 MB | BrandCos 0,9906 frente a 0,9864 de base |

Control causal QK-Only con identico presupuesto de 270.336 parametros: degrada el modelo base de 0,9826 a 0,9739 y aumenta el error de centroide un 15,7 %. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM: no disponible de forma explicita; los cartuchos ocupan entre 1,83 y 3,54 MB (unos 14 MB los siete), pero el backbone ACE-Step 1.5 Turbo no declara aqui su requisito de memoria.
- GPU recomendadas: Apple Silicon con aceleracion MLX para uso local (hasta 9,0 veces tiempo real, RTF 0,111-0,184); GPU T4 de Google Colab para ejecucion en navegador; el autor indica que puede ejecutarse en Chromebooks y portatiles mediante Colab.
- Consumer GPU: si, segun la model card, cualquier portatil o Chromebook con acceso a Colab T4; el detalle de VRAM por cuantizacion no esta disponible.
- Despliegue: libreria `mlx` para Apple Silicon, fusion mediante `lycoris_net.merge_to()`, y cuaderno de Google Colab publicado por el autor; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF de 0,111 a 0,184 en Apple Silicon (hasta 9,0 veces mas rapido que tiempo real), segun el autor.

## Comparativa con modelos similares

| Modelo | Naturaleza | Parametros entrenables | Tamano en disco | Idiomas | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|---|
| ZERA Music Global v1 (cartucho VO-Only) | Adaptador LoKr sobre ACE-Step 1.5 | 270.336 | 1,83 MB | ko, en, ja, es | ZERA SF-1.1 | Hugging Face |
| ZERA Music Global v1 (cartucho QKVO) | Adaptador LoKr sobre ACE-Step 1.5 | 540.672 | 1,83-3,54 MB | ko, en, ja, es | ZERA SF-1.1 | Hugging Face |
| LoRA documentado en la model card | Adaptador LoRA sobre el mismo backbone | 11.010.000 | 42,05 MB | no disponible | no disponible | Referencia de la model card |
| ACE-Step 1.5 Turbo (base) | Modelo completo texto-a-musica | No disponible | No disponible | No disponible | MIT | Hugging Face (ACE-Music/Ace-Step1.5) |

Otros modelos comparables de generacion musical (por ejemplo, MusicGen) no se mencionan en la informacion proporcionada, por lo que no hay datos para compararlos.

## Limitaciones y advertencias

- La licencia ZERA SF-1.1 restringe el uso a personas, investigacion y pequenas empresas internas (menos de 1000 millones de KRW o 1 millon de USD de ingresos anuales y un maximo de 5 puestos); el uso comercial fuera de estos limites no esta permitido sin licencia adicional.
- El backbone ACE-Step 1.5 es MIT, pero la combinacion con los cartuchos queda sujeta a la licencia del adaptador.
- El repositorio figura con 0,0 GB y 0 descargas en el momento de la consulta; el contenido de los pesas podria no estar publicado o ser incompleto.
- No hay datos de sesgos, tasas de alucinacion ni evaluaciones humanas independientes; las metricas presentadas (BrandCos, CentErr) son internas del autor.
- No se documenta el comportamiento fuera de los cinco generos y cuatro idiomas declarados.
- La inferencia acelerada en Apple Silicon depende de MLX; el rendimiento en otras plataformas no esta documentado.
- No se especifican requisitos de memoria del backbone ni opciones de cuantizacion, lo que dificulta planificar el despliegue en produccion.
- El cuaderno de Colab es un gist personal del autor y puede no mantenerse a largo plazo.

## Enlaces

- Hugging Face: https://huggingface.co/WonseokJayJung/ZERA-Music-Global-v1
- Modelo base: https://huggingface.co/ACE-Music/Ace-Step1.5
- Cuaderno de Google Colab: https://colab.research.google.com/gist/wonseokjung/90c914ab71113c9466a4ac894ed45e53/ZERA_Music_Global_Colab.ipynb
- Sitio del proyecto: https://www.ezerai.xyz
- Licencia: archivo LICENSE en el repositorio de Hugging Face
