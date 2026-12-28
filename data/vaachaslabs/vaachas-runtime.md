# VaachasLabs/vaachas-runtime

## Resumen

Vaachas Runtime es un paquete de binarios de inferencia distribuido en el repositorio de Hugging Face `VaachasLabs/vaachas-runtime`, publicado por VaachasLabs el 25 de diciembre de 2026 y actualizado el 28 de diciembre de 2026. No es un modelo de lenguaje en si, sino el runtime necesario para ejecutar el modelo Ternary Vaachas 1.0 30B, que emplea un formato GGUF comprimido propietario que las herramientas estandar de GGUF (llama.cpp, LM Studio, Ollama) no pueden cargar.

El repositorio, de 6,9 GB, incluye dos paquetes binarios para Linux x86-64: una build CUDA con cubins para sm_80, sm_86, sm_89 y sm_90 mas PTX de respaldo para sm_80, y una build solo CPU con requisito AVX2. Los binarios derivan de llama.cpp bajo licencia MIT y se publican con codigo fuente de kernels en el repositorio de GitHub del proyecto. Su relevancia es practica: es la unica via documentada para ejecutar un modelo de 30B en formato ternario comprimido, con servidor HTTP compatible con la interfaz de `llama-server`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Runtime de inferencia (binarios derivados de llama.cpp) para modelos GGUF ternarios comprimidos |
| Parametros totales | No aplica (el runtime no tiene parametros; el modelo objetivo es Ternary Vaachas 1.0 30B) |
| Parametros activos | No aplica |
| Longitud de contexto | Configurable por flag `-c`; ejemplos documentados de 8192 (CPU) y 16384 (GPU) |
| Tipos de cuantizacion | Formato GGUF propietario del modelo objetivo; variable de entorno `VAACHAS_V2_Q8=1` para ruta rapida de decodificacion en AVX2 |
| Idiomas soportados | No disponible |
| Licencia | MIT (binarios); OpenSSL incluido bajo Apache 2.0; CUDA runtime, cuBLAS y NCCL son propietarios de NVIDIA y no se redistribuyen |
| Formato de pesos | Binarios `vaachas-cuda-runtime.tar.gz` y `vaachas-cpu-runtime.tar.gz`; pesos en GGUF propietario |

## Arquitectura y entrenamiento

El runtime se compone de dos paquetes empaquetados en tar.gz. El paquete CUDA incluye cubins compilados para las arquitecturas sm_80 (A100), sm_86 (RTX 30-series), sm_89 (RTX 40-series) y sm_90 (H100), con respaldo PTX para sm_80, librerias OpenSSL empaquetadas y rpath `$ORIGIN` para resolver las librerias relativas al directorio del binario. El paquete CPU esta pensado para x86-64 con AVX2 o superior, con modulos de backend y librerias incluidas. Ambos exponen un binario `llama-server` con interfaz HTTP y flags compatibles con llama.cpp (`-m`, `-ngl`, `-c`, `-np`, `-t`, `--host`, `--port`).

No es un modelo entrenado: no hay datos de entrenamiento, RLHF/DPO ni innovaciones arquitectonicas del modelo en si en la informacion disponible. La innovacion del paquete es el soporte de un layout GGUF comprimido propietario que el upstream de llama.cpp no puede interpretar. El runtime CPU reempaqueta los pesos en carga y requiere entre 15 y 16 GB de RAM en ejecucion, con 24 GB como minimo practico y 32 GB recomendado.

## Capacidades

- Ejecucion de modelos GGUF en formato propietario ternario comprimido que llama.cpp estandar, LM Studio y Ollama no pueden cargar.
- Servidor HTTP local (`llama-server`) en `127.0.0.1:8080` por defecto, con flags compatibles con llama.cpp.
- Inferencia en GPU NVIDIA via CUDA (cubins para sm_80, sm_86, sm_89, sm_90 y PTX sm_80).
- Inferencia solo CPU en Linux x86-64 con AVX2, con ruta rapida de decodificacion activable mediante `VAACHAS_V2_Q8=1`.
- Script de inicio rapido multiplataforma (`vaachas-quickstart.sh` y `vaachas-quickstart.ps1` para Windows con WSL2) que detecta hardware, descarga y verifica checksums.
- Verificacion de integridad mediante SHA-256 publicado para ambos paquetes.
- No soporta tool calling, agentes, vision, audio ni capacidades multilingues propias: esas dependen del modelo que se cargue.

## Casos de uso

- Despliegue de Ternary Vaachas 1.0 30B en produccion: el runtime es el unico camino documentado para cargar el modelo en su formato GGUF comprimido; se lanzaria `llama-server` con el binario CUDA o CPU y se expondria la API HTTP en red interna.
- Servidor de inferencia en A100 o H100: la build CUDA incluye cubins nativos para sm_80 y sm_90, por lo que el modelo se ejecutaria con `-ngl 99` y contexto de hasta 16384 tokens sin compilacion adicional.
- Servidor de inferencia en RTX 3090, 4080 o 4090: los cubins sm_86 y sm_89 cubren estas arquitecturas directamente; el modelo de 30B ternario se carga totalmente en GPU.
- Servidores sin GPU: la build CPU con AVX2 permite ejecutar el modelo en maquinas Linux x86-64 con al menos 24-32 GB de RAM, activando `VAACHAS_V2_Q8=1` para acelerar la decodificacion.
- Entornos Windows mediante WSL2: el script `vaachas-quickstart.ps1` automatiza deteccion de hardware, descarga, verificacion de checksum y arranque del servidor dentro de WSL2.
- Integracion en contenedores CUDA: como las librerias CUDA 12.4 (cudart, cuBLAS, NCCL) no se redistribuyen, el runtime encaja en imagenes de contenedor de NVIDIA que ya las incluyan, evitando instalar el toolkit completo en el host.
- Validacion de integridad en pipelines de despliegue: los SHA-256 publicados de ambos paquetes permiten verificar descargas antes de lanzar el servidor en infraestructura automatizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU: cubins CUDA para sm_80 (A100), sm_86 (RTX 30-series), sm_89 (RTX 40-series) y sm_90 (H100), mas PTX sm_80 como respaldo. Requiere librerias CUDA 12.4 (cudart, cuBLAS, NCCL) presentes en el sistema.
- CPU: Linux x86-64 con AVX2; el runtime CPU reempaqueta pesos en carga y necesita 15-16 GB de RAM en ejecucion. Minimo practico de 24 GB de RAM total, 32 GB recomendados; 16 GB no es viable y swap no sustituye al reempaquetado porque la decodificacion recorre todos los pesos en cada token.
- Cabe en GPU consumer (RTX 30-series y 40-series) merced a los cubins sm_86 y sm_89, aunque el requisito de VRAM real depende del modelo cargado (Ternary Vaachas 1.0 30B).
- Despliegue: `llama-server` del paquete tar.gz, lanzado desde el directorio del paquete para resolver librerias por rpath relativo; scripts quickstart para automatizacion. No se documenta compatibilidad con vLLM, TGI, Ollama ni llama.cpp upstream.
- Latencia y throughput: no disponibles. La flag `VAACHAS_V2_Q8=1` habilita la ruta rapida de decodificacion en AVX2, sin cifras concretas publicadas.

## Comparativa con modelos similares

No disponible. El runtime no tiene equivalentes publicados que ejecuten el formato GGUF comprimido propietario; llama.cpp, LM Studio y Ollama son las herramientas de inferencia GGUF de referencia, pero la propia model card afirma que no pueden cargar este layout.

## Limitaciones y advertencias

- No es un modelo: las capacidades de lenguaje, razonamiento y codigo dependen exclusivamente del modelo Ternary Vaachas 1.0 30B que se le pase.
- El formato GGUF es propietario; herramientas estandar de GGUF no lo cargan. Existe dependencia del proveedor y del binario publicado.
- En CPU, el requisito de memoria es alto (24 GB minimo, 32 GB recomendado) y no se alivia con swap.
- La build GPU necesita CUDA runtime, cuBLAS y NCCL 12.4 instalados en el sistema; no se redistribuyen.
- Solo Linux x86-64 esta soportado directamente; Windows requiere WSL2 y no hay builds para ARM ni macOS.
- Las librerias OpenSSL se resuelven via rpath `$ORIGIN`, por lo que el binario debe ejecutarse desde el directorio del paquete.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de contexto o idioma, al no tratarse de un modelo.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: proyecto reciente sin validacion comunitaria publicada.
- La licencia MIT aplica a los binarios y al codigo fuente de los kernels; las dependencias CUDA tienen licencia propietaria de NVIDIA.

## Enlaces

- Hugging Face: https://huggingface.co/VaachasLabs/vaachas-runtime
- Modelo objetivo: https://huggingface.co/VaachasLabs/Ternary-Vaachas-1.0-30B-GGUF
- Codigo fuente de kernels: https://github.com/VaachasLabs/vaachas-runtime
- llama.cpp (proyecto base): https://github.com/ggml-org/llama.cpp
